# Bölüm 20: HTTP ve Web'in Çalışma Biçimi

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 20

## Hedef

Bu dizin, kitabın 20. bölümündeki laboratuvar çalışmalarının (Laboratuvar 20.1: HTTP'yi elle konuşmak) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `cerez_uygulamasi.py` | Bölüm 20: Çerezle kullanıcı tanıyan, KASITLI OLARAK GÜVENSİZ küçük bir web uygulaması. |
| `test_b20.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-20 -q`

## Adımlar

**Laboratuvar 20.1: HTTP'yi elle konuşmak**

1. Sunucu makinenizde `python3 -m http.server 8000` başlatın. `atolye` makinesinden `nc sunucu-ip 8000` ile bağlanıp bir `GET / HTTP/1.1` isteğini elle yazın (Host başlığı ve boş satırla).
2. `curl -v`, `curl -I` ve `curl -X POST -d` ile istekler gönderin; istek ve yanıt başlıklarını kaydedip her birinin anlamını yazın.
3. Tarayıcının geliştirici araçlarında (F12 → Ağ/Network) sık kullandığınız bir sitenin ana sayfasını yükleyin: kaç istek yapılıyor, hangi alan adlarına, hangi çerezler hangi özelliklerle (`Secure`, `HttpOnly`, `SameSite`) ayarlanıyor?
4. Depodaki hazır `labs/bolum-20/cerez_uygulamasi.py` uygulamasını çalıştırın (`pip install flask`, sonra `python3 cerez_uygulamasi.py`). Uygulama, giriş yapınca bir çerez ayarlar ve çerezi okuyarak sizi tanır. "ayse" olarak giriş yapın, ardından tarayıcının geliştirici araçlarında (F12) çerezin değerini `admin` yapıp sayfayı yenileyin: Yönetici paneli açılır. Bu, Bölüm 28'de imzalı oturumların neden gerektiğini gösterecek. (Uygulamanın kodunu Bölüm 38-39'dan sonra satır satır okuyabileceksiniz.)
5. Aynı uygulamayı Nginx ters vekil arkasına koyun ve uygulamanın gördüğü istemci IP'sini `X-Forwarded-For` başlığıyla karşılaştırın.

## Teslim

`labs/bolum-20/` dizinine çerez deneyinizin ekran görüntüsünü, Nginx yapılandırmanızı ve gözlem notlarınızı ekleyin. Bu uygulamayı Bölüm 28–30'da güvenli hale getireceksiniz.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
