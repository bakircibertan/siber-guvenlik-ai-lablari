# Bölüm 9: Diskler, Bellek, Çekirdek ve Donanım

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 9

## Hedef

Bu dizin, kitabın 9. bölümündeki laboratuvar çalışmalarının (Laboratuvar 9.1: Diskler, şifreleme ve kaynak izleme) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `disk_izle.sh` | Bölüm 9: Kök dosya sistemi %80'den fazla doluysa syslog'a uyarı yazar. |

## Adımlar

**Laboratuvar 9.1: Diskler, şifreleme ve kaynak izleme**

Bu laboratuvarı sunucu sanal makinenizde, gerçek veri içermeyen bir **dosya** üzerinde yapın; sisteminizin diskini biçimlendirmeyin.

1. `lsblk`, `df -h`, `free -h`, `uptime` ve `dmesg | tail -20` çıktılarını kaydedip her birinin ne söylediğini yorumlayın.
2. 200 MB'lık bir dosya oluşturun (`truncate -s 200M kasa.img`), bunu bir döngü aygıtına bağlayın ve **LUKS** ile şifreleyin (`cryptsetup luksFormat`), açın, ext4 ile biçimlendirip bağlayın, içine bir dosya yazın, bağlantıyı kesip kapatın. Kapalıyken `strings kasa.img | head` ile içerikte okunabilir bir şey kalıp kalmadığına bakın.
3. `cryptsetup luksDump` çıktısında anahtar türetme fonksiyonunu (Argon2id) bulun ve Bölüm 27'deki parola özetleme bilgileriyle ilişkilendirin.
4. `stress-ng` (veya basit bir `yes > /dev/null` döngüsü) ile CPU yükü oluşturup `top`/`htop` ile gözlemleyin; aynı anda `vmstat 2` çıktısını kaydedin.
5. Depodaki hazır `labs/bolum-09/disk_izle.sh` betiğini inceleyin: Disk doluluğu %80'i aşarsa `logger` ile syslog'a uyarı yazar. Betiği cron ile her 10 dakikada çalışacak şekilde ayarlayın (Bölüm 7). Uyarıyı görmek için betikteki `esik` değerini geçici olarak 1 yapın ve uyarıyı `journalctl -t disk_izle` ile bulun. (Betik yazmayı Bölüm 10'da öğreneceksiniz; o zaman bu betiği kendiniz yeniden yazın.)

## Teslim

`labs/bolum-09/` dizinine LUKS adımlarınızı açıklayan notu, cron satırınızı ve `journalctl` çıktısını ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 10'da Bash betik yazmayı öğrendikten sonra bu laboratuvara dönün ve adımları bir betiğe dönüştürün.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
