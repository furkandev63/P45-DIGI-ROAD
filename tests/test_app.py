import unittest, tempfile, sqlite3, time
from contextlib import closing
from pathlib import Path
from app import create_app, PILOTS
from engine import evaluate, DIMENSIONS, question_set, maturity

def uniform(value):return {f'{key}_{i}':value for key,*_ in DIMENSIONS for i in range(3)}
class DigiRoadTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=str(Path(self.tmp.name)/'test.db')
        self.app=create_app({'TESTING':True,'DATABASE':self.path})
        self.c=self.app.test_client()
    def tearDown(self):self.tmp.cleanup()
    def token(self):
        with self.c.session_transaction() as s:return s['csrf']
    def login(self,role='manager'):
        self.c.get('/login')
        user,pw=('yonetici','DigiRoad2026!') if role=='manager' else ('danisman','Danisman2026!')
        r=self.c.post('/login',data={'csrf':self.token(),'username':user,'password':pw},follow_redirects=True)
        self.assertEqual(r.status_code,200)
    def sql(self,query,params=()):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute(query,params).fetchall()
    def test_TV01_seed_and_compare(self):
        """TV-01: three distinct seeded profiles and comparison page."""
        self.login(); r=self.c.get('/')
        for p in PILOTS:self.assertIn(p[0].encode(),r.data)
        self.assertEqual(len(self.sql('SELECT * FROM companies')),3)
        self.assertEqual(len(self.sql('SELECT * FROM assessments')),3)
        for cid in range(1,4):
            r=self.c.get(f'/companies/{cid}');self.assertEqual(r.status_code,200);self.assertIn('yol haritası'.encode(),r.data)
    def test_TV02_formula(self):
        """TV-02: independently calculated 50/100 and weighted nonuniform case."""
        r=evaluate(uniform(2),'Perakende','Türkiye');self.assertEqual(r['score'],50);self.assertEqual(r['common'],50)
        vals=uniform(0)
        for i in range(3):vals[f'process_{i}']=4
        r=evaluate(vals,'Perakende','Türkiye')
        self.assertEqual(r['score'],round(140/(1+1.2+1.21+1.2+1.1+1.4),1))
        self.assertEqual(r['common'],16.7)
    def test_TV03_limits(self):
        """TV-03: zero and maximum bounds, complete versus no roadmap."""
        a=evaluate(uniform(0),'Diğer','Diğer');b=evaluate(uniform(4),'Diğer','Diğer')
        self.assertEqual((a['score'],len(a['roadmap'])),(0,6));self.assertEqual((b['score'],len(b['roadmap'])),(100,0))
        self.assertEqual([maturity(x) for x in (0,25,50,75,100)],['Başlangıç','Gelişmekte','Yerleşmekte','İleri','İleri'])
    def test_TV04_invalid_answers(self):
        """TV-04: incomplete, out-of-range, and invalid numeric responses rejected."""
        self.login()
        for vals in ({},uniform(5),uniform(-1),{**uniform(2),'security_0':'abc'}):
            r=self.c.post('/companies/1/survey',data={'csrf':self.token(),**vals});self.assertEqual(r.status_code,400)
        self.assertEqual(len(self.sql('SELECT * FROM assessments')),3)
    def test_TV05_localization(self):
        """TV-05: sector/country change prompts and weight while common score stays fixed."""
        vals=uniform(1);vals['data_0']=4
        a=evaluate(vals,'Perakende','Türkiye');b=evaluate(vals,'Lojistik','Almanya')
        self.assertEqual(a['common'],b['common']);self.assertNotEqual(a['score'],b['score'])
        self.assertNotEqual(question_set('Perakende','Türkiye'),question_set('Lojistik','Almanya'))
        self.assertNotEqual(a['context'],b['context'])
    def test_TV06_priority(self):
        """TV-06: independently computed priority, phase, descending rank."""
        r=evaluate(uniform(0),'Diğer','Diğer')
        security=next(x for x in r['rows'] if x['key']=='security')
        self.assertEqual(security['priority'],97);self.assertEqual(security['phase'],'0–3 ay')
        self.assertEqual([x['priority'] for x in r['roadmap']],sorted([x['priority'] for x in r['roadmap']],reverse=True))
    def test_TV07_create_assessment_history(self):
        """TV-07: new evaluation is recorded without overwriting prior answers."""
        self.login()
        r=self.c.post('/companies/1/survey',data={'csrf':self.token(),**uniform(4)},follow_redirects=True)
        self.assertEqual(r.status_code,200);self.assertIn(b'100.0',r.data)
        self.assertEqual(len(self.sql('SELECT * FROM assessments WHERE company_id=1')),2)
        self.assertEqual(self.c.get('/companies/1/assessments/1').status_code,200)
        self.assertEqual(self.c.get('/companies/2/assessments/1').status_code,404)
    def test_TV08_action_persistence(self):
        """TV-08: progress changes survive a new connection and a new app."""
        self.login(); aid=self.sql('SELECT id FROM actions WHERE assessment_id=1 LIMIT 1')[0][0]
        self.assertEqual(self.c.post(f'/actions/{aid}',data={'csrf':self.token(),'status':'Tamamlandı'}).status_code,302)
        self.assertEqual(self.sql('SELECT status FROM actions WHERE id=?',(aid,))[0][0],'Tamamlandı')
        other=create_app({'TESTING':True,'DATABASE':self.path}).test_client()
        other.get('/login')
        with other.session_transaction() as s: token=s['csrf']
        other.post('/login',data={'csrf':token,'username':'yonetici','password':'DigiRoad2026!'})
        self.assertIn('Tamamlandı'.encode(),other.get('/companies/1').data)
        self.assertEqual(self.c.post(f'/actions/{aid}',data={'csrf':self.token(),'status':'wrong'}).status_code,400)
    def test_TV09_role_and_csrf(self):
        """TV-09: guest redirect, wrong password, write boundary, CSRF validation."""
        self.assertEqual(self.c.get('/').status_code,302)
        self.c.get('/login')
        self.assertEqual(self.c.post('/login',data={'csrf':self.token(),'username':'yonetici','password':'wrong'}).status_code,200)
        self.assertEqual(self.c.get('/').status_code,302)
        self.login('consultant')
        self.assertEqual(self.c.get('/companies/1').status_code,200)
        self.assertEqual(self.c.get('/companies/new').status_code,403)
        self.assertEqual(self.c.post('/companies/1/survey',data={'csrf':self.token(),**uniform(2)}).status_code,403)
        aid=self.sql('SELECT id FROM actions LIMIT 1')[0][0]
        self.assertEqual(self.c.post(f'/actions/{aid}',data={'csrf':self.token(),'status':'Tamamlandı'}).status_code,403)
        self.assertEqual(self.c.post('/logout').status_code,400)
        self.assertEqual(self.c.post('/logout',data={'csrf':self.token()}).status_code,302)
    def test_TV10_create_company(self):
        """TV-10: profile validation, successful creation and first evaluation."""
        self.login();data={'csrf':self.token(),'name':'Test Firması','sector':'Diğer','country':'Diğer','city':'Test','employees':250}
        self.assertEqual(self.c.post('/companies/new',data=data).status_code,400)
        data['employees']=25
        self.assertEqual(self.c.post('/companies/new',data=data).status_code,302)
        self.assertEqual(len(self.sql('SELECT * FROM companies')),4)
        self.assertEqual(self.c.post('/companies/4/survey',data={'csrf':self.token(),**uniform(2)}).status_code,302)
    def test_TV11_csv_export(self):
        """TV-11: readable UTF-8 CSV with six dimensions and correct company restriction."""
        self.login('consultant');r=self.c.get('/companies/1/export/1')
        self.assertEqual(r.status_code,200)
        self.assertEqual(len(r.data.decode('utf-8-sig').splitlines()),7)
        self.assertIn('Gerekçe',r.data.decode('utf-8-sig'))
        self.assertEqual(self.c.get('/companies/2/export/1').status_code,404)
    def test_TV12_response_time(self):
        """TV-12: local test client response for each of the three scenarios under 2 seconds."""
        self.login();times=[]
        for cid in (1,2,3):
            t=time.perf_counter();r=self.c.get(f'/companies/{cid}');elapsed=time.perf_counter()-t
            self.assertEqual(r.status_code,200);self.assertLess(elapsed,2);times.append(elapsed)
        print('TV-12 local response seconds:',', '.join(f'{t:.4f}' for t in times))
if __name__=='__main__':unittest.main(verbosity=2)
