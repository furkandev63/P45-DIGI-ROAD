# Ek 1 için doğrulama ve izlenebilirlik
P45 — öğrenci projesi. Aşağıdaki sonuçlar otomatik test ortamında ölçülmüştür; gerçek kullanıcı başarısını ölçmez. Hedef tarihleri kurgusal altı aylık hibe planına aittir.

| Hedef (SMART) | Gereksinim ve öncelik | Kabul ölçütü | WP / teslim | Test / sonuç | Gösterge |
|---|---|---|---|---|---|
| H1 M4'e dek 3 kurgusal profilin tamamının değerlendirilmesi | FG-01 Zorunlu, P45: profil/karşılaştırma | 3 farklı kayıt, her biri raporlanabilir | WP3 D3.1 | TV-01, TV-10 / geçti | 3/3 profil |
| H1 | FG-02 Zorunlu, P45: 18 soruyu doğrula, 0–100 puan hesapla | Eşit/ayrışık, minimum/maksimum testleri doğru; geçersiz giriş reddedilir | WP3 D3.1 | TV-02–04 / geçti | 3/3 test |
| H2 M4'e dek 3 profilde açıklanabilir yerel sonuç | FG-03 Zorunlu, P45: sektör ve ülke uyarlaması | Soru, ağırlık ve sonuç değişirken ortak puan sabit kalır | WP3 D3.1 | TV-05 / geçti | 2 bağlam karşılaştırıldı |
| H3 M5'e dek 3 profil için boşluk temelli yol haritası | FG-04 Zorunlu, P45: gerekçeli öncelik/dönem | 75 altı boyutların sıralanması, doğru indeks | WP3 D3.1 | TV-03, TV-06 / geçti | 3/3 profil yolları |
| H3 | FG-05 Zorunlu, P45: eylem panosu | Durum değişikliği yeni oturumda korunur | WP3 D3.1 | TV-08 / geçti | 1/1 kalıcılık testi |
| H4 M5'e dek kayıt geçmişi ve aktarım | FG-06 Önemli, izlenebilirlik: geçmiş + CSV | Yeni sonuç ayrı kayıt; CSV altı boyut | WP3 D3.1 | TV-07, TV-11 / geçti | 2/2 test |
| H4 | KG-01 Zorunlu, etik: rol sınırı + CSRF | Danışman yazamaz, geçersiz CSRF 400 | WP4 D4.1 | TV-09 / geçti | 1/1 test |
| H4 | KG-02 Önemli, performans: profil yanıtı | Yerel Flask test istemcisi yanıtı <2 sn | WP4 D4.1 | TV-12 / geçti | 3/3 istek |

Kaynak: P45 konusu ve AB başvuru şablonu. Test öncesi: Python 3.12, Flask 3.1.3, bağımsız geçici SQLite dosyası. Test kanıtı: tests/test_app.py ve docs/test_sonuclari.txt. Testlerin yürütülme sırası otomasyon çıktısındadır.

## Test kayıtları (girdi / ön koşul / beklenen / gözlenen)
| Kod | Girdi ve ön koşul | Beklenen | Gözlenen |
|---|---|---|---|
| TV-01 | Yeni test DB, yönetici giriş | Üç firma ve raporlar | 3 şirket, 3 değerlendirme, 3 HTTP 200 |
| TV-02 | 18 yanıt 2; daha sonra sadece süreç boyutu 4 | 50 ortak/uyarlanmış; ikinci örnek ağırlıklı formül | Assert eşleşti |
| TV-03 | Tüm yanıtlar 0 ve 4 | 0/100; 6/0 eylem | Assert eşleşti |
| TV-04 | Eksik, 5, −1, abc | 400, kayıt artmaz | 4 hata 400, kayıt sayısı 3 |
| TV-05 | Aynı yanıtlar, TR perakende ve DE lojistik | Ortak sabit, uyarlanmış puan ve yerel bağlam farklı | Assert eşleşti |
| TV-06 | Tüm yanıt 0; Diğer/Diğer | Güvenlik önceliği 97; kısa dönem; azalan sıralama | Assert eşleşti |
| TV-07 | Firma 1 yeni 4 yanıtları | Ayrı değerlendirme, geçmiş korunur | 2 kayıt; yabancı değerlendirme adresi 404 |
| TV-08 | Eylemi Tamamlandı yap; yeni uygulama | Kalıcı durum, geçersiz durum reddi | Tamamlandı; 400 |
| TV-09 | Misafir, yanlış parola, danışman POST, CSRF yok | Giriş gerekir, yazma 403, CSRF 400 | Tüm HTTP sınırları geçti |
| TV-10 | Çalışan 250 ve 25; yeni anket | 250 reddedilir; 25 kaydedilir | 400; yeni şirket ve değerlendirme 302 |
| TV-11 | Danışman CSV ve yanlış şirket/değerlendirme | 6 boyut + başlık; yanlış ilişki 404 | 7 satır, UTF-8; 404 |
| TV-12 | 3 yerel profil isteği | Her biri <2 s | Süreler test_sonuclari.txt dosyasında |

Henüz ölçülmeyenler: gerçek kullanıcılar ile yardımsız görev başarısı, yatırım getirisi, erişilebilirlik uzman denetimi ve yüksek yük altında performans. Pilot planında ayrıca doğrulanmalıdır.
