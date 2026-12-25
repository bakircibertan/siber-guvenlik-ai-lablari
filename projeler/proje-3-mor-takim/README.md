# Proje 3: Mor Takım — Saldır, Tespit Et, Düzelt

**Kısım III bitirme projesi** (Bölüm 26-37) · Seviye: Orta · Süre: 25-35 saat

## Senaryo
Bir e-ticaret girişimi, ürün arama ve sipariş API'sini yayına almadan önce sizden üç şapkayla çalışmanızı istiyor: **kırmızı** (zafiyetleri bul ve kanıtla), **mavi** (bu saldırıları loglardan tespit et), **yeşil/geliştirici** (kodu düzelt ve bir daha olmamasını CI ile garanti et).

Hedefler (yalnızca kendi makinenizde): `labs/bolum-29/zafiyetli_uygulama.py`, `labs/bolum-28/fatura_uygulamasi.py` ve `ortam/docker-compose.web.yml` içindeki Juice Shop.

## Görevler
1. **Kapsam ve tehdit modeli** (`KAPSAM.md`, `TEHDIT-MODELI.md`): angajman kuralları; veri akış diyagramı ve STRIDE tablosu.
2. **Kırmızı:** En az **6 bulgu** (en az 4 farklı CWE sınıfı: enjeksiyon, XSS, erişim denetimi, yol geçişi, iş mantığı/yarış durumu, güvenlik yapılandırması). Her biri `sablonlar/bulgu.md` biçiminde, CVSS 4.0 puanlı.
3. **Mavi:** Uygulamaya yapılandırılmış (JSON) erişim logu ekleyin. Her bulgu için bir tespit yazın (Sigma kuralı veya Python dedektörü) ve saldırıyı yeniden oynatarak tetiklendiğini gösterin. Yanlış pozitifleri ölçmek için normal trafik üreten bir betik ekleyin.
4. **Yeşil:** Zafiyetleri düzeltin; her düzeltme için "önce başarılı, sonra başarısız" bir pytest yazın. CI'a Semgrep (`labs/bolum-37/semgrep-kurallari.yml` + kendi kuralınız), pip-audit ve gitleaks ekleyin.
5. **Konteyner:** Düzeltilmiş uygulamayı root olmayan, salt okunur dosya sistemli bir konteynerde çalıştırın (Bölüm 36).
6. **Rapor:** `RAPOR.md` (`sablonlar/sizma-testi-raporu.md`) + `TESPIT.md` (tespit kapsamı matrisi: bulgu × tespit × yanlış pozitif oranı).

## Teslim edilecek dosyalar
```
KAPSAM.md  TEHDIT-MODELI.md  RAPOR.md  TESPIT.md
uygulama/ (düzeltilmiş kod + Dockerfile)  testler/  tespitler/ (sigma/, dedektor.py)  trafik/ (normal_trafik.py, saldiri_tekrar.py)
.github/workflows/  (veya depo kökündeki CI'a eklenen adımlar)
```

## Puanlama (100)
| Ölçüt | Puan | "Mükemmel" ne demek? |
|---|---|---|
| Kapsam ve tehdit modeli | 10 | Güven sınırları doğru; her bulgu bir tehdide bağlanıyor |
| Bulgular | 25 | 6+ bulgu, yeniden üretilebilir adımlar, doğru CVSS, iş etkisi |
| Tespit | 25 | Her bulgu için çalışan tespit; yanlış pozitif oranı ölçülmüş; kör noktalar dürüstçe yazılmış |
| Düzeltme ve regresyon testleri | 25 | Kök neden düzeltilmiş (yama değil); her düzeltmenin testi var; CI yeşil |
| İletişim | 15 | Yönetici özeti tek sayfada; geliştiriciye yönelik öneriler kod örnekli |

**Ek puan (en fazla +10):** Juice Shop'ta zinciri (iki bulgunun birleşimiyle daha büyük etki) belgelemek.
