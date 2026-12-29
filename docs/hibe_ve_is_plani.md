# AB başvuru raporu için çalışma taslağı (kurgusal)
Bu belge Word başvuru formunun yerine geçmez. Hibe uygulama formundaki StudyAI finansman modelini P45 için yeniden hesaplayan eğitim senaryosudur. Gerçek AB hibe koşulu veya gerçek harcama değildir.

**Çağrı:** Kurgusal ders çağrısı — KOBİ Dijital Dönüşüm ve Uyarlanabilir Karar Destek Çözümleri (IA-benzeri). 6 ay. Hedef: KOBİ yöneticilerinin dijital dönüşüm önceliklerini ölçülebilir ve izlenebilir hale getirmek. Koordinatör: Öğrenci/prototip geliştiricisi. Hibe senaryosundaki teknik ekip ile Türkiye ve Almanya pilot işletmeleri kurgusaldır; gerçek ortaklık kurulmamıştır.

## İş paketleri / Gantt (X = faaliyet)
| WP | Sorumlu (senaryo) | M1 | M2 | M3 | M4 | M5 | M6 | Çıktı |
|---|---|---|---|---|---|---|---|---|
| WP1 Yönetim | Koordinatör | X | X | X | X | X | X | D1.1 Yönetim, risk ve bütçe planı |
| WP2 Gereksinim ve tasarım | Teknik ekip | X | X | | | | | D2.1 Mimari ve gereksinimler |
| WP3 Prototip | Teknik ekip | | | X | X | X | | D3.1 Çalışan prototip |
| WP4 Pilot ve doğrulama | Pilot sorumluları | | | | | X | X | D4.1 Pilot/test raporu |
| WP5 Yaygınlaştırma | Koordinatör | X | | | | X | X | D5.1 Demo, kullanım ve bakım planı |

MS1 M2 sonunda gereksinim ve tasarım onayı (D2.1); WP3 buna bağlıdır. MS2 M5 sonunda prototip/kabul testleri (D3.1) tamamlanır; pilot değerlendirme bundan sonra. MS3 M6 sonunda üç simüle pilot raporu ve teslim kontrolü. Takvim, ders prototipinin fiilî geliştirme süresini değil önerilen hibe projesini anlatır.

## Personel ve diğer giderler (tümü varsayımsal EUR)
| WP / ortak rolü | Personel hesabı | Kişi-ay | Personel € | Diğer gider hesabı | Diğer € | Doğrudan € |
|---|---|---:|---:|---|---:|---:|
| WP1 koordinasyon | 6 ay × 1/3 × 3000 | 2 | 6000 | Yönetim/dokümantasyon hizmeti 1 × 1500 | 1500 | 7500 |
| WP2 teknik ekip | 2 ay × %100 × 2500 | 2 | 5000 | Kullanıcı senaryosu hazırlama 2 × 500 | 1000 | 6000 |
| WP3 teknik ekip | 5 kişi-ay × 3400 (birden fazla personel) | 5 | 17000 | Sunucu/altyapı 5 × 500 | 2500 | 19500 |
| WP4 pilot ekipleri | 2 kişi-ay × 2750 | 2 | 5500 | Güvenlik testi 1 × 2500 | 2500 | 8000 |
| WP5 koordinasyon | 1 ay × %50 × 3000 | 0,5 | 1500 | Eğitim/tanıtım 1 × 2500 | 2500 | 4000 |
| TOPLAM | | 11,5 | 35000 | | 10000 | 45000 |

Aylık maliyet ve birim harcamalar eğitim senaryosu varsayımlarıdır, piyasa teklifi değildir. WP bütçeleri doğrudan maliyetin dağılımıdır, ek gider sayılmaz. WP3'te 5 kişi-ay, 3 aylık dönemde birden çok kurgusal uzman katkısı varsayar.

- Doğrudan maliyet: 45.000 €. Dolaylı (%10): 4.500 €. Toplam uygun maliyet: **49.500 €**.
- Hibe: min(49.500 × %80, 50.000) = **39.600 €**. Eş finansman 9.900 €. Mevcut öz kaynak 15.000 €; kalan kapasite 5.100 €.
- Hibe ödemeleri: başlangıç %50 = 19.800; M3 sonu %30 = 11.880; final %20 = 7.920.
- Alternatif hibe oranları (aynı bütçe): %50/50.000 tavan → 24.750 hibe, 24.750 eş; %70/50.000 → 34.650, 14.850; %80/50.000 → 39.600, 9.900; %100/50.000 → 49.500, 0; %90/35.000 → 35.000, 14.500.

| Dönem | Ay başı € | Hibe € | Harcama € | Kalan € |
|---|---:|---:|---:|---:|
| Başlangıç | 15000 | 19800 | 0 | 34800 |
| M1 | 34800 | 0 | 8000 | 26800 |
| M2 | 26800 | 0 | 8000 | 18800 |
| M3 | 18800 | 11880 | 9000 | 21680 |
| M4 | 21680 | 0 | 8000 | 13680 |
| M5 | 13680 | 0 | 8000 | 5680 |
| M6 | 5680 | 0 | 8500 | -2820 |
| Final | -2820 | 7920 | 0 | 5100 |

Toplam harcama 49.500. M6'da 2.820 € geçici finansman açığı; ödeme zamanlaması nedeniyle. Öneri: sözleşme izinleriyle harcama takvimini düzenlemek veya önceden köprü finansmanını garanti etmek. Finansman ve nakit açığı birbirinden ayrıdır.

Kriz senaryosu (formdaki varsayımlar): personel +3.000, sunucu +1.800, ek güvenlik testi +2.500 = 7.300. Yeni toplam 56.800, sabit hibe 39.600, yeni öz kaynak 17.200, 2.200 € açık. Tanıtım giderinden 1.500 ve altyapı giderinden 1.200 tasarruf planı (onay ve kalite şartıyla) toplam 2.700. Yeni bütçe 54.100, öz kaynak 14.500 ve kalan kapasite 500. Güvenlik testi iptal edilmez. Nakit planı yeniden hesaplanmadan kriz sonrası zamanlamanın karşılanabilir olduğu iddia edilemez.

## Riskler
| Risk / WP | Olasılık / etki | Önlem | Gerçekleşirse / sorumlu |
|---|---|---|---|
| R1 Pilot verisi bulunamaz / WP4 | Orta/Yüksek | Sentetik veri seti, görev tanımı | Simülasyon ile açıkça sınırlı rapor / pilot lideri |
| R2 Hatalı puan / WP3 | Orta/Yüksek | Formül birim testleri, sınır değerleri | Sürüm düzelt, testleri tekrarla / teknik ekip |
| R3 Takvim gecikmesi / WP1 | Yüksek/Yüksek | Zorunlu modülleri önce geliştir | Kapsamı çekirdek modüllerle dondur / koordinatör |
| R4 Yetkisiz değişiklik / WP3 | Orta/Yüksek | Hash, rol, CSRF, parametreli sorgu | Erişimi durdur, kayıtları incele / teknik ekip |
| R5 Nakit açığı / WP1 | Yüksek/Yüksek | Aylık nakit izleme, köprü finansmanı | Ödeme takvimi revizyonu / koordinatör |
| R6 Yerel ağırlıkların yanlılığı / WP2 | Orta/Orta | Ortak puanı ayrı tut, katsayı açıklaması | Pilot geri bildirimiyle kalibre et / teknik ekip |

## Pilot ve sürdürülebilirlik
Üç kurgusal şirket, iki ülke ve üç sektör. Ortak görev: giriş, mevcut sonuç, 18 soru, puan gerekçesi, yol haritası, durum güncelleme, CSV. Simüle testlerde üç şirketin sonuçları doğrulanmıştır. Gerçek danışman ve yönetici kullanıcılarıyla görev başarısı hedefi ≥%80 (M6, henüz ölçülmedi), süre hedefi gerçek kullanıcı testinde ayrıca belirlenir. Yerel uyarlamanın amacı aynı çekirdekten farklı sektör ve ülke gereksinimlerine uyarlanabilir gösterge seti sağlamaktır. Ölçülen kod testi, gerçek işletme etkisi olarak sunulmaz. Sonraki aşamada gerçek pilot, uzman görüşü, lisans seçimi, veri güvenliği ve bakım süreci planlanır.
