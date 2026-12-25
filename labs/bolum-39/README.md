# Bölüm 39: Güvenlik İçin Python

> Kısım IV (Python ve Yapay Zekâ) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 39

## Hedef

Bu dizin, kitabın 39. bölümündeki laboratuvar çalışmalarının (Laboratuvar 39.1: Güvenlik otomasyonu araç seti) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. GPU gerekmez.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `basliklar.py` | Bölüm 30 ve 39: Bir web sitesinin güvenlik başlıklarını denetlemek. |
| `erisim_logu.py` | Bölüm 39: Web erişim logundan saldırı kalıplarını raporlamak. |
| `tarayici.py` | Basit TCP port tarayıcı (yalnızca izinli sistemlerde kullanın). |
| `test_b39.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-39 -q`

## Adımlar

**Laboratuvar 39.1: Güvenlik otomasyonu araç seti**

1. Port tarayıcıyı `tarayici.py` olarak kaydedin. Kendi bilgisayarınızda `python3 -m http.server 8000 --bind 127.0.0.1` çalışırken tarayın. Ardından Bölüm 31'deki Metasploitable laboratuvarınızı tarayıp sonuçları Nmap ile karşılaştırın.
2. Tarayıcıya, sonuçları JSON olarak kaydeden bir `-o/--cikti` seçeneği ekleyin.
3. Tarayıcıyı `asyncio` ile yeniden yazın ve 1–65535 aralığında iki sürümün sürelerini karşılaştırın (yalnızca `127.0.0.1` üzerinde!).
4. Bir web sunucusunun güvenlik başlıklarını (Bölüm 30: HSTS, CSP, X-Content-Type-Options, Referrer-Policy) `requests` ile kontrol edip eksik olanları raporlayan bir betik yazın. Kendi laboratuvar sunucunuz ve sık kullandığınız birkaç büyük sitenin ana sayfası üzerinde deneyin (yalnızca normal bir tarayıcı ziyareti kadar istek yapın).
5. Bölüm 20'deki erişim logu biçiminde bir dosya oluşturun (veya laboratuvarınızdaki DVWA'nın Apache logunu kullanın) ve şunları raporlayan bir analiz betiği yazın: En çok istek yapan IP'ler, 404 oranı yüksek olanlar (dizin taraması işareti), yol geçişi (`..`), SQL enjeksiyonu (`' OR`, `UNION`) ve XSS (`<script`) kalıpları içeren istekler.
6. Bu bölümdeki güvensiz kalıplar tablosundan beş tanesini içeren küçük bir Python dosyası yazın ve `bandit` ile tarayın. Hangilerini yakaladı?

## Teslim

`labs/bolum-39/` dizinindeki port tarayıcı, güvenlik başlığı denetleyicisi ve erişim logu analizcisini testleriyle birlikte tamamlayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-39`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
