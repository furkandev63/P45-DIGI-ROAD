# DIGI-ROAD · D2.1 Tasarım paketi
## Mimari (çalışan bileşenler)
```mermaid
flowchart LR
 A[Yönetici] --> B[Tarayıcı: HTML CSS JS]
 C[Danışman] --> B
 B <-->|HTTP GET POST + oturum| D[Flask rotaları]
 D --> E[Kimlik, rol, CSRF ve giriş doğrulama]
 E --> F[engine.py: puanlama, öncelik ve uyarlama]
 E <-->|Parametreli SQL| G[(SQLite)]
 F --> D
 D --> H[CSV dışa aktarım]
 H --> B
```
Dış servis kullanılmaz. HTTP form gönderimi küçük yerel prototipin ihtiyaçlarını karşılar; CSV tablo yapısı Excel ve diğer analiz araçlarında kullanılabilir. JSON yanıtları, değerlendirme kaydı içinde saklanır. API veya AB entegrasyonu tamamlanmış gibi gösterilmemelidir.

## ER (çalışan veri modeli)
```mermaid
erDiagram
 USERS {
  int id PK
  string username UK
  string password "hash"
  string role
 }
 COMPANIES ||--o{ ASSESSMENTS : "değerlendirilir"
 ASSESSMENTS ||--o{ ACTIONS : "eylemleri"
 COMPANIES {
  int id PK
  string name
  string sector
  string country
  string city
  int employees
 }
 ASSESSMENTS {
  int id PK
  int company_id FK
  string answers "JSON 18 yanıt"
  string sector
  string country
  string created
 }
 ACTIONS {
  int id PK
  int assessment_id FK
  string dimension
  string status
 }
```
USERS rolü bütün yerel veriye erişim düzeyini belirler; şirkete özel kullanıcı bağlama bu sürümde yoktur. ASSESSMENTS bir şirketin geçmiş yanıtlarını ve bağlamını korur. ACTIONS değerlendirme ve boyut ikilisine benzersiz bağlanır. Çıktılar değişmeyen v1 modelinden tekrar hesaplanır; ileride model sürümü de kayıt başına saklanmalıdır.

## Skor ve yol haritası
- Boyut puanı = (3 yanıt toplamı / 12) × 100.
- Ortak puan = 6 boyutun aritmetik ortalaması.
- Uyarlanmış puan = Σ(boyut puanı × sektör ağırlığı × ülke çarpanı) / Σ(sektör ağırlığı × ülke çarpanı).
- 0–24,9 başlangıç; 25–49,9 gelişmekte; 50–74,9 yerleşmekte; 75–100 ileri.
- Boyut puanı 75 altındaysa eylem üret. Öncelik = 0,60 × eksiklik + 0,25 × etki/5 ×100 + 0,15 × (6−maliyet)/5 ×100. 65+ kısa, 45–64,9 orta, 45 altı uzun vadeli. Eşit öncelikte boyut kodu sıralanır.
- Değerlendirme bir kez kaydedilir, yeni değerlendirme ayrı kayıt oluşturur. Eylem durumu sadece bağlı değerlendirmeyi etkiler.
- Ülke ve sektör ağırlıkları, sorular ve öneriler engine.py içinde tanımlıdır. Tamamı varsayımsal olup hukukî uygunluk veya resmi sertifika değildir.
