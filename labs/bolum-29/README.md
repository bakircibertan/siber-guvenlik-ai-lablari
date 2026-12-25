# Bölüm 29: Web Uygulama Güvenliği I: Enjeksiyon ve XSS

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 29

## Hedef

Bu dizin, kitabın 29. bölümündeki laboratuvar çalışmalarının (Laboratuvar 29.1: DVWA ile enjeksiyon ve XSS) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `dosyalar/belge.txt` |  |
| `guvenli_uygulama.py` | Bölüm 29: Aynı uygulamanın düzeltilmiş sürümü. |
| `test_b29_web.py` | Her zafiyetin zafiyetli sürümde ÇALIŞTIĞINI, düzeltilmiş sürümde ÇALIŞMADIĞINI doğrular. |
| `zafiyetli_uygulama.py` | Bölüm 29: KASITLI OLARAK ZAFİYETLİ eğitim uygulaması. |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-29 -q`

## Adımlar

**Laboratuvar 29.1: DVWA ile enjeksiyon ve XSS**

1. DVWA'yı yukarıdaki komutla başlatın, `http://127.0.0.1:8080` adresinden `admin` / `password` ile giriş yapın, "Create / Reset Database" düğmesine basın ve "DVWA Security" ayarını **low** yapın.
2. **SQL Injection** sayfasında önce `1` girin, sonra `1' OR '1'='1` girin. Sonuçları karşılaştırın. `ORDER BY` ile sütun sayısını bulun, sonra `UNION SELECT` ile `users` tablosundaki kullanıcı adlarını ve parola özetlerini listeleyin. Özetlerin türünü tanıyabiliyor musunuz? (Bölüm 27'ye göre bu neden kötü bir seçim?)
3. "View Source" ile low, medium, high ve impossible seviyelerinin kodlarını karşılaştırın. Impossible seviyesinde hangi teknik kullanılıyor?
4. **Command Injection** sayfasında `127.0.0.1; id` deneyin. Hangi kullanıcı olarak komut çalıştırdınız?
5. **XSS (Reflected)** ve **XSS (Stored)** sayfalarında `<script>alert(document.domain)</script>` deneyin. Medium seviyesinde hangi filtre var ve nasıl atlatılabilir? Impossible seviyesindeki çözümü inceleyin.
6. Tüm bu işlemleri Burp Suite üzerinden yapın ve Repeater ile istekleri elle değiştirmeyi deneyin.
7. Kendi küçük Flask uygulamanızda, bu bölümdeki her zafiyetli kod örneğini ve düzeltilmiş halini yazıp test edin.

## Teslim

`labs/bolum-29/` dizinindeki zafiyetli eğitim uygulamasını ve düzeltilmiş sürümünü inceleyin; her zafiyet için bir bulgu raporu (`sablonlar/bulgu.md`) yazın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-29`.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
