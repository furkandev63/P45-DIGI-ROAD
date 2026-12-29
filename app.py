import os, sqlite3, secrets, json, csv, io
from pathlib import Path
from functools import wraps
from flask import Flask, g, render_template, request, redirect, url_for, session, flash, abort, Response
from werkzeug.security import generate_password_hash, check_password_hash
from engine import DIMENSIONS, SECTORS, COUNTRIES, SCALE, evaluate, question_set

BASE=Path(__file__).resolve().parent
SCHEMA="""
CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, password TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN ('manager','consultant')));
CREATE TABLE IF NOT EXISTS companies(id INTEGER PRIMARY KEY, name TEXT NOT NULL, sector TEXT NOT NULL, country TEXT NOT NULL, city TEXT NOT NULL, employees INTEGER NOT NULL CHECK(employees BETWEEN 1 AND 249));
CREATE TABLE IF NOT EXISTS assessments(id INTEGER PRIMARY KEY, company_id INTEGER NOT NULL REFERENCES companies(id), answers TEXT NOT NULL, sector TEXT NOT NULL, country TEXT NOT NULL, created TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS actions(id INTEGER PRIMARY KEY, assessment_id INTEGER NOT NULL REFERENCES assessments(id), dimension TEXT NOT NULL, status TEXT DEFAULT 'Bekliyor' CHECK(status IN ('Bekliyor','Devam ediyor','Tamamlandı')), UNIQUE(assessment_id,dimension));
"""
STATUSES=['Bekliyor','Devam ediyor','Tamamlandı']
PILOTS=[
 ('MaviSepet Perakende','Perakende','Türkiye','İstanbul',15,[1,1,0,2,1,1,0,1,1,1,0,1,2,1,1,1,0,1]),
 ('Marmara Üretim','Üretim','Türkiye','Bursa',65,[2,2,2,3,2,3,2,1,2,2,2,1,2,2,3,1,2,2]),
 ('NordRoute Lojistik','Lojistik','Almanya','Berlin',40,[3,3,4,3,4,3,3,3,4,3,2,3,3,3,3,4,3,4])]
def create_app(config=None):
    app=Flask(__name__)
    instance=BASE/'instance'; instance.mkdir(exist_ok=True)
    secretfile=instance/'.secret'
    if not config:
        if not secretfile.exists(): secretfile.write_text(secrets.token_hex(32),encoding='utf-8')
        secret=os.environ.get('DIGIROAD_SECRET') or secretfile.read_text()
    else: secret='test-only-secret'
    app.config.update(DATABASE=str(instance/'digiroad.db'),SECRET_KEY=secret,SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax',MAX_CONTENT_LENGTH=65536)
    if config: app.config.update(config)
    def db():
        if 'db' not in g:
            g.db=sqlite3.connect(app.config['DATABASE']); g.db.row_factory=sqlite3.Row
            g.db.execute('PRAGMA foreign_keys=ON')
        return g.db
    @app.teardown_appcontext
    def close(_):
        conn=g.pop('db',None)
        if conn: conn.close()
    def save_assessment(cid,sector,country,answers):
        result=evaluate(answers,sector,country)
        conn=db()
        aid=conn.execute('INSERT INTO assessments(company_id,answers,sector,country) VALUES(?,?,?,?)',(cid,json.dumps(answers),sector,country)).lastrowid
        conn.executemany('INSERT INTO actions(assessment_id,dimension) VALUES(?,?)',[(aid,r['key']) for r in result['roadmap']])
        conn.commit()
        return aid
    with app.app_context():
        conn=db(); conn.executescript(SCHEMA)
        if not conn.execute('SELECT 1 FROM users LIMIT 1').fetchone():
            conn.executemany('INSERT INTO users(username,password,role) VALUES(?,?,?)',[(u,generate_password_hash(p),r) for u,p,r in [('yonetici','DigiRoad2026!','manager'),('danisman','Danisman2026!','consultant')]])
            conn.commit()
        if not conn.execute('SELECT 1 FROM companies LIMIT 1').fetchone():
            for name,sector,country,city,employees,vals in PILOTS:
                cid=conn.execute('INSERT INTO companies(name,sector,country,city,employees) VALUES(?,?,?,?,?)',(name,sector,country,city,employees)).lastrowid
                answers=dict(zip([f'{k}_{i}' for k,*_ in DIMENSIONS for i in range(3)],vals))
                save_assessment(cid,sector,country,answers)
    @app.before_request
    def csrf():
        if 'csrf' not in session: session['csrf']=secrets.token_hex(24)
        if request.method=='POST' and not secrets.compare_digest(session['csrf'],request.form.get('csrf','')): abort(400, 'Geçersiz form güvenlik anahtarı.')
    @app.context_processor
    def common(): return dict(csrf=session.get('csrf'),role=session.get('role'),username=session.get('username'))
    def auth(write=False):
        def deco(fn):
            @wraps(fn)
            def decorated(*a,**kw):
                if 'uid' not in session: return redirect(url_for('login'))
                if write and session.get('role')!='manager': abort(403)
                return fn(*a,**kw)
            return decorated
        return deco
    def company(cid):
        c=db().execute('SELECT * FROM companies WHERE id=?',(cid,)).fetchone()
        if c is None: abort(404)
        return c
    def assessment(cid,aid=None):
        if aid is None: a=db().execute('SELECT * FROM assessments WHERE company_id=? ORDER BY id DESC LIMIT 1',(cid,)).fetchone()
        else: a=db().execute('SELECT * FROM assessments WHERE company_id=? AND id=?',(cid,aid)).fetchone()
        if not a: return None,None
        return a,evaluate(json.loads(a['answers']),a['sector'],a['country'])
    @app.route('/login',methods=['GET','POST'])
    def login():
        if request.method=='POST':
            user=db().execute('SELECT * FROM users WHERE username=?',(request.form.get('username',''),)).fetchone()
            if user and check_password_hash(user['password'],request.form.get('password','')):
                session.clear(); session.update(uid=user['id'],role=user['role'],username=user['username'])
                return redirect(url_for('home'))
            flash('Kullanıcı adı veya parola yanlış.','error')
        return render_template('login.html')
    @app.post('/logout')
    @auth()
    def logout():
        session.clear(); return redirect(url_for('login'))
    @app.get('/')
    @auth()
    def home():
        entries=[]
        for c in db().execute('SELECT * FROM companies ORDER BY id'):
            a,r=assessment(c['id'])
            stats=db().execute("SELECT count(*) total, sum(status='Tamamlandı') done FROM actions WHERE assessment_id=?",(a['id'],)).fetchone() if a else None
            entries.append(dict(c=c,a=a,r=r,total=stats['total'] if stats else 0,done=(stats['done'] or 0) if stats else 0))
        return render_template('home.html',entries=entries,assessed=sum(e['r'] is not None for e in entries),avg=round(sum(e['r']['common'] for e in entries if e['r'])/max(1,sum(e['r'] is not None for e in entries)),1))
    @app.route('/companies/new',methods=['GET','POST'])
    @auth(write=True)
    def new_company():
        if request.method=='POST':
            f=request.form
            try:
                name=f.get('name','').strip(); city=f.get('city','').strip(); n=int(f.get('employees',''))
                if not 1<=len(name)<=100 or not 1<=len(city)<=80 or not 1<=n<=249 or f.get('sector') not in SECTORS or f.get('country') not in COUNTRIES: raise ValueError()
            except ValueError: flash('Geçerli şirket adı, şehir, sektör, ülke ve 1–249 çalışan girin.','error'); return render_template('new.html',sectors=SECTORS,countries=COUNTRIES),400
            conn=db(); cid=conn.execute('INSERT INTO companies(name,sector,country,city,employees) VALUES(?,?,?,?,?)',(name,f['sector'],f['country'],city,n)).lastrowid;conn.commit()
            return redirect(url_for('survey',cid=cid))
        return render_template('new.html',sectors=SECTORS,countries=COUNTRIES)
    @app.route('/companies/<int:cid>/survey',methods=['GET','POST'])
    @auth(write=True)
    def survey(cid):
        c=company(cid); a,r=assessment(cid); old=json.loads(a['answers']) if a else {}
        questions=question_set(c['sector'],c['country'])
        if request.method=='POST':
            try:
                answers={f'{k}_{i}':int(request.form[f'{k}_{i}']) for k,*_ in DIMENSIONS for i in range(3)}
                aid=save_assessment(cid,c['sector'],c['country'],answers)
            except (ValueError,KeyError):
                flash('Tüm 18 soruyu 0–4 arasında puanlayın.','error')
                return render_template('survey.html',c=c,questions=questions,scale=SCALE,old=old),400
            flash('Yeni değerlendirme kaydedildi. Önceki sonuçlar ve eylemler geçmişte saklandı.','success')
            return redirect(url_for('detail',cid=cid,aid=aid))
        return render_template('survey.html',c=c,questions=questions,scale=SCALE,old=old)
    @app.get('/companies/<int:cid>')
    @app.get('/companies/<int:cid>/assessments/<int:aid>')
    @auth()
    def detail(cid,aid=None):
        c=company(cid); a,r=assessment(cid,aid)
        if aid and not a: abort(404)
        history=db().execute('SELECT id,created FROM assessments WHERE company_id=? ORDER BY id DESC',(cid,)).fetchall()
        actions={x['dimension']:x for x in db().execute('SELECT * FROM actions WHERE assessment_id=?',(a['id'],))} if a else {}
        return render_template('detail.html',c=c,a=a,r=r,actions=actions,history=history,statuses=STATUSES,done=sum(x['status']=='Tamamlandı' for x in actions.values()),phases=['0–3 ay','3–6 ay','6–12 ay'])
    @app.post('/actions/<int:action_id>')
    @auth(write=True)
    def action_update(action_id):
        x=db().execute('SELECT actions.*, assessments.company_id FROM actions JOIN assessments ON assessments.id=actions.assessment_id WHERE actions.id=?',(action_id,)).fetchone()
        if not x: abort(404)
        status=request.form.get('status')
        if status not in STATUSES: abort(400)
        db().execute('UPDATE actions SET status=? WHERE id=?',(status,action_id)); db().commit()
        flash('Eylem durumu güncellendi.','success')
        return redirect(url_for('detail',cid=x['company_id'],aid=x['assessment_id'])+'#eylemler')
    @app.get('/companies/<int:cid>/export/<int:aid>')
    @auth()
    def export(cid,aid):
        c=company(cid);a,r=assessment(cid,aid)
        if not a: abort(404)
        statuses={x['dimension']:x['status'] for x in db().execute('SELECT * FROM actions WHERE assessment_id=?',(aid,))}
        out=io.StringIO(); w=csv.writer(out,delimiter=';')
        w.writerow(['Boyut','Puan','Ağırlık','Öncelik','Dönem','Eylem','Sorumlu','Durum','Gerekçe'])
        for x in r['rows']:
            w.writerow([x['label'],x['score'],x['weight'],x['priority'],x['phase'] if x['active'] else '-',x['action'] if x['active'] else 'İzle',x['owner'],statuses.get(x['key'],'İzle'),x['reason']])
        return Response('\ufeff'+out.getvalue(),mimetype='text/csv',headers={'Content-Disposition':f'attachment; filename=P45_sirket_{cid}_degerlendirme_{aid}.csv'})
    @app.get('/method')
    @auth()
    def method():return render_template('method.html',sectors=SECTORS,countries=COUNTRIES)
    @app.errorhandler(400)
    @app.errorhandler(403)
    @app.errorhandler(404)
    def err(e):return render_template('error.html',code=e.code,message={400:'Geçersiz istek veya veri.',403:'Bu işlem için yönetici yetkisi gerekiyor.',404:'İstenen kayıt bulunamadı.'}[e.code]),e.code
    return app

if __name__=='__main__':
    create_app().run(host='127.0.0.1',port=5000,debug=False)
