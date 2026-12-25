# Bölüm 7: Süreçler, Servisler ve Zamanlanmış Görevler

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 7

## Hedef

Bu dizin, kitabın 7. bölümündeki laboratuvar çalışmalarının (Laboratuvar 7.1: Kalıcılık avı) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `kalicilik_avi.sh` | Bölüm 7: Linux kalıcılık noktalarını listele (ATT&CK: T1053.003, T1543.002, T1546.004, T1098.004) |

## Adımlar

**Laboratuvar 7.1: Kalıcılık avı**

`sunucu` makinenizde (anlık görüntü aldıktan sonra) kendi "saldırgan" kalıcılık mekanizmalarınızı kurun:

1. `veli` kullanıcısının crontab'ına her 5 dakikada bir `/tmp/.x.sh` betiğini çalıştıran bir satır ekleyin.
2. `/etc/systemd/system/sistem-guncelleyici.service` adında, masum görünen ama `/tmp/.y.sh` betiğini çalıştıran bir servis oluşturup etkinleştirin.
3. `ali` kullanıcısının `.bashrc` dosyasının sonuna `/tmp/.z.sh &` satırını ekleyin.

Ardından bir arkadaşınızdan (veya bir hafta sonra kendinizden) bu sistemi incelemesini isteyin: Bu bölümdeki komutlarla üç mekanizmanın hepsi bulunabiliyor mu? Bulguları zaman damgalarıyla birlikte raporlayın. Bittiğinde anlık görüntüye geri dönün.

## Teslim

`labs/bolum-07/` dizinine kalıcılık noktalarını listeleyen betiğinizi ve bulduğunuz mekanizmaları ATT&CK teknik kimlikleriyle eşleyen bir tablo ekleyin (Bölüm 26'da tamamlayacaksınız).

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 10'da Bash betik yazmayı öğrendikten sonra bu laboratuvara dönün ve adımları bir betiğe dönüştürün.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
