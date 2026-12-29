# DIGI-ROAD — P45
**KOBİ Dijital Olgunluk ve Yol Haritası**  
v1.0 · 29.12.2026

Yerel çalışan Flask + SQLite prototipi. Kurgusal KOBİ profillerinde 18 sorudan 6 boyut puanı hesaplar, sektöre ve ülkeye göre uyarlanmış olgunluğu gerekçelendirir, öncelikli yatırım eylemlerini üretir ve durumlarını kaydeder.
## Canlı Prototip

https://furkandev34.pythonanywhere.com

DIGI-ROAD, PythonAnywhere üzerinde yayımlanmıştır. Uygulama eğitim amaçlıdır ve kurgusal şirket verileri içerir.
## Windows / VS Code kurulum (Python 3.10 veya üstü; 3.12 ile test edildi)
1. ZIP'i tamamen çıkarın (ZIP içinden çalıştırmayın).
2. VS Code > File > Open Folder ile **DIGI-ROAD** klasörünü açın.
3. Terminal > New Terminal. Aşağıdaki komutları sırayla çalıştırın (PowerShell):
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe app.py
   ```
   `py` bulunamazsa ilk komutta `python` kullanın; Python'un PATH'e ekli olması gerekir. İlk bağımlılık kurulumu internet isteyebilir. PowerShell aktivasyon ilkesi değişikliği gerekmez.
4. Tarayıcıda **http://127.0.0.1:5000** açın. Sunucu çalıştığı sürece erişilebilir. Durdurmak için terminalde Ctrl+C.
5. Alternatif: `BASLAT.bat` dosyasına çift tıklayın (Python mevcut olmalı); sanal ortamı kurar ve sunucuyu başlatır. Adresi tarayıcıda açın.
6. Linux/macOS: `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`, `.venv/bin/python app.py`.

## Demo hesapları
| Rol | Kullanıcı | Parola |
|---|---|---|
| Yönetici | yonetici | DigiRoad2026! |
| Danışman (salt okunur) | danisman | Danisman2026! |

Hesaplar yerel demo içindir. Danışman bütün şirketlerin sonuçlarını okuyabilir/dışa aktarabilir fakat anket, şirket ekleme ve eylem güncelleme yapamaz. Yönetici bütün demo şirketlerini yönetir. Parolalar SQLite içinde hash olarak tutulur. İnternete açılmak için tasarlanmamıştır; gerçek dağıtım öncesinde demo parolaları kaldırılmalı, şirketler arası yetki, HTTPS, yedekleme, veri silme ve güvenlik denetimi eklenmelidir.

## Hızlı sunum
1. Yönetici ile giriş yapın. Genel bakışta üç kurgusal pilot şirketin ortak ve uyarlanmış puanlarını gösterin.
2. MaviSepet'i açın (düşük olgunluk). Her boyutun altında hesaplama gerekçesini ve düşük yanıtları açın.
3. Yeni değerlendirme düğmesinden anketi açın; 18 soruyu doldurun veya önceden seçili cevaplardan birini değiştirin. Kaydedin.
4. Yeni puanı, ülke/sektör bağlamını ve yol haritasını gösterin; eski değerlendirmeyi geçmiş listesinden seçebilirsiniz.
5. Bir eylemi Devam ediyor / Tamamlandı yapıp Güncelle'ye basın. Sayfayı yenileyin; kayıt SQLite'da kalır.
6. CSV raporu indirin. Yazdır seçeneği ile tarayıcının PDF'ye kaydet komutunu kullanabilirsiniz.
7. Marmara Üretim ve NordRoute Lojistik profillerini karşılaştırın. Puanlama yöntemi sayfasında formülleri gösterin.
8. Çıkış yapıp danışman hesabından girin. Salt okunur ekranı gösterin.

## Veri tabanı
`instance/digiroad.db` ilk çalıştırmada örnek verilerle otomatik oluşturulur. `instance/.secret` ilk açılışta yerel oturum anahtarı olarak oluşur. Demo verilerini sıfırlamak için **uygulama kapalıyken** mevcut veritabanını yedekleyip silin, ardından yeniden başlatın. Bu işlem değişikliklerinizi siler. Tablolar: users, companies, assessments, actions. Örnek şirketler gerçek kurum değildir.

## Testler
Proje klasöründe çalıştırın:
```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```
Testler geçici veritabanı kullanır; gerçek demo dosyasına yazmaz. Test çıktısı ve izlenebilirlik, docs klasöründedir.

## Dosyalar
- app.py: Flask rotaları, oturum, rol kontrolü, SQL işlemleri, CSV.
- engine.py: gösterge setleri, kural tabanlı hesaplama, yol haritası.
- templates/: HTML sayfaları; static/: CSS ve JavaScript (harici CDN gerekmez).
- instance/: İlk çalıştırmada üretilen yerel SQLite veritabanı (depoya dahil edilmez).
- tests/: 12 otomatik test.
- docs/: mimari, test/pilot kanıtları, rapora aktarılabilecek proje planı.

## Sınırlar ve teslim notu
Olgunluk endeksi ve 1–5 etki/maliyet değerleri ders için oluşturulmuş varsayımlardır; doğrulanmış AB veya ülke standardı değildir. Gerçek kullanıcı/pilot araştırması yapılmamıştır. Tüm pilotlar simülasyondur. Bu paket çalışan prototip ve ilgili kanıtlardır; hocanın doldurulmuş Word şablonu, basılı rapor, kamuya açık kod deposu ve çevrimiçi demo ayrı teslim işleri olarak kalır. Yerel bağlantı yalnızca uygulamanın çalıştığı makinede açılır.

Tarayıcı görsel doğrulaması: bu çalışma ortamında Chromium çalışmadığı ve indirme engellendiği için ekran görüntüsü alınmadı. Flask test istemcisi ve gerçek yerel HTTP sunucusu üzerinden doğrulama yapıldı. Kendi Windows tarayıcınızda sunumdan önce adımları uygulayın.
