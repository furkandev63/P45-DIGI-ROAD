"""Deterministic, transparent educational assessment model (not an official EU index)."""
DIMENSIONS = [
 ('strategy','Dijital strateji',['Yazılı dijital dönüşüm hedefleri var mı?','Yatırım bütçesi ve sorumlular belirli mi?','Dijital performans düzenli ölçülüyor mu?'], 'Dijital dönüşüm planı ve KPI sistemi oluştur', 'Yönetim', 4, 2),
 ('tech','Teknoloji altyapısı',['İş uygulamaları entegre mi?','Bulut veya merkezi sistemler kullanılıyor mu?','Sistemlerin bakımı düzenli yapılıyor mu?'], 'Altyapı envanteri çıkar ve sistem entegrasyonunu planla', 'BT', 4, 4),
 ('security','Siber güvenlik',['Çok faktörlü kimlik doğrulama yaygın mı?','Yedekleme ve geri yükleme testleri yapılıyor mu?','Erişim yetkileri ve güvenlik politikaları kontrol ediliyor mu?'], 'MFA, erişim kontrolü ve yedekleme testlerini uygula', 'BT / Güvenlik', 5, 2),
 ('data','Veri ve analitik',['Veriler merkezi ve tutarlı mı?','Karar süreçlerinde raporlar kullanılıyor mu?','Veri kalitesi ve erişim kuralları tanımlı mı?'], 'Veri sözlüğü ve yönetim raporları oluştur', 'Veri ekibi', 4, 3),
 ('people','İnsan ve kültür',['Çalışanlar dijital beceri eğitimi alıyor mu?','Değişim süreçleri çalışanlarla planlanıyor mu?','Dijital yetkinlikler düzenli değerlendiriliyor mu?'], 'Dijital beceri ve değişim yönetimi eğitimleri başlat', 'İK', 3, 2),
 ('process','Süreç otomasyonu',['Tekrarlayan görevler otomatikleştirildi mi?','İş süreçleri dijital olarak izleniyor mu?','Müşteri veya tedarikçi işlemleri dijital kanallarda mı?'], 'Manuel süreçleri haritala ve bir otomasyon pilotu başlat', 'Operasyon', 5, 4),
]
SECTORS = {
 'Perakende': {'strategy':1,'tech':1.2,'security':1.1,'data':1.2,'people':1,'process':1.4},
 'Üretim': {'strategy':1,'tech':1.4,'security':1.2,'data':1.1,'people':1,'process':1.5},
 'Lojistik': {'strategy':1,'tech':1.2,'security':1.2,'data':1.5,'people':1,'process':1.3},
 'Diğer': {d[0]:1 for d in DIMENSIONS}}
COUNTRIES = {
 'Türkiye': {'note':'Yerel bağlam: veri envanteri ve KVKK farkındalığı (hukuki uygunluk denetimi değildir).','weights':{'security':1.1,'people':1.1},'context':'Dijital beceriler ve veri koruma süreçleri'},
 'Almanya': {'note':'Yerel bağlam: veri sorumluluğu ve GDPR farkındalığı (hukuki uygunluk denetimi değildir).','weights':{'security':1.2,'data':1.1},'context':'Veri yönetişimi ve erişim kontrolleri'},
 'Diğer': {'note':'Ortak gösterge seti; yerel gereksinimler ayrıca incelenmelidir.','weights':{},'context':'Ortak gösterge seti'}}
SCALE = ['Yok / uygulanmıyor','Başlangıç','Kısmen uygulanıyor','Düzenli uygulanıyor','Ölçülüyor ve iyileştiriliyor']
SECTOR_ACTIONS = {
 'Perakende':{'process':'Stok ve e-ticaret sipariş akışını entegre et','data':'Satış ve stok performansı raporlarını oluştur'},
 'Üretim':{'process':'Üretim iş emirleri ve kalite kayıtlarını dijitalleştir','tech':'Üretim sistemleri ve ERP entegrasyonunu pilotla'},
 'Lojistik':{'process':'Sevkiyat ve teslimat iş akışını otomatikleştir','data':'Teslimat ve rota performansı panosu oluştur'}}
def question_set(sector,country):
    result=[]
    for key,label,questions,*_ in DIMENSIONS:
        qs=list(questions)
        if key=='process':
            qs[2]={'Perakende':'Stok, satış ve e-ticaret kanalları dijital bağlantılı mı?','Üretim':'Üretim iş emirleri ve kalite kayıtları dijital mi?','Lojistik':'Sevkiyat ve teslimat kayıtları dijital izleniyor mu?'}.get(sector,qs[2])
        if key=='security':
            qs[2]={'Türkiye':'Veri envanteri, erişim kuralları ve yerel veri koruma farkındalığı gözden geçiriliyor mu?','Almanya':'Veri sorumluluğu, erişim ve GDPR farkındalığı düzenli gözden geçiriliyor mu?'}.get(country,qs[2])
        result.append((key,label,qs))
    return result

def maturity(score):
    return 'Başlangıç' if score<25 else 'Gelişmekte' if score<50 else 'Yerleşmekte' if score<75 else 'İleri'
def evaluate(answers,sector,country):
    expected={f'{key}_{i}' for key,*_ in DIMENSIONS for i in range(3)}
    if set(answers)!=expected or any(type(v)!=int or not 0<=v<=4 for v in answers.values()):
        raise ValueError('18 yanıtın her biri 0–4 arasında tam sayı olmalıdır.')
    rows=[]
    for key,label,questions,action,owner,impact,cost in DIMENSIONS:
        vals=[answers[f'{key}_{i}'] for i in range(3)]
        score=sum(vals)/12*100
        weight=SECTORS[sector][key]*COUNTRIES[country]['weights'].get(key,1)
        # Priority index (0–100): gap 60%, benefit 25%, affordability 15%.
        priority=round(.60*(100-score)+.25*(impact/5*100)+.15*((6-cost)/5*100),1)
        phase='0–3 ay' if priority>=65 else '3–6 ay' if priority>=45 else '6–12 ay'
        focus=question_set(sector,country)
        weak=[q for k,_,qs in focus if k==key for i,q in enumerate(qs) if vals[i]<=1]
        action=SECTOR_ACTIONS.get(sector,{}).get(key,action)
        if key=='security' and country!='Diğer': action+='; yerel veri koruma farkındalığını gözden geçir'
        rows.append(dict(key=key,label=label,score=round(score,1),raw=score,weight=round(weight,3),priority=priority,phase=phase,action=action,owner=owner,impact=impact,cost=cost,weak=weak,active=score<75,reason=f'Yanıt toplamı {sum(vals)}/12; gösterge ağırlığı {weight:.2f}.'))
    total=round(sum(r['raw']*r['weight'] for r in rows)/sum(r['weight'] for r in rows),1)
    common=round(sum(r['raw'] for r in rows)/len(rows),1)
    return dict(score=total,common=common,level=maturity(total),rows=rows,roadmap=sorted([r for r in rows if r['active']],key=lambda r:(-r['priority'],r['key'])),context=COUNTRIES[country]['note'])
