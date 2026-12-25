# Bölüm 5: Metin İşleme, Yönlendirme ve Editörler

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 5

## Hedef

Bu dizin, kitabın 5. bölümündeki laboratuvar çalışmalarının (Laboratuvar 5.1: Kendi logunuzu üretin ve analiz edin) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `analiz.sh` | Bölüm 5: Nginx erişim logu hızlı analizi |

## Adımlar

**Laboratuvar 5.1: Kendi logunuzu üretin ve analiz edin**

1. `sunucu` sanal makinenize Nginx kurun: `sudo apt install nginx`.
2. `atolye` makinenizden tarayıcıyla `http://192.168.56.101/` adresini (kendi sunucu IP'nizi) açın; birkaç olmayan sayfa isteyin (`/admin`, `/wp-login.php`).
3. `curl` ile şüpheli istekler gönderin: `curl "http://192.168.56.101/?id=1%27%20OR%20%271%27=%271"` ve `curl -A "sqlmap/1.8" http://192.168.56.101/`.
4. Sunucuda `/var/log/nginx/access.log` dosyasını yukarıdaki komutlarla analiz edin. Kendi isteklerinizi bulabildiniz mi?
5. Bulgularınızı 5–6 satırlık bir "olay özeti" olarak yazın: kim, ne zaman, ne denedi, başarılı oldu mu?

## Teslim

`labs/bolum-05/` dizinine analiz komutlarınızı tek bir `analiz.sh` betiğinde toplayın ve olay özetinizi ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 10'da Bash betik yazmayı öğrendikten sonra bu laboratuvara dönün ve adımları bir betiğe dönüştürün.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
