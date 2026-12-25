# Bölüm 4: Dosya Sistemi ve Dosya İşlemleri

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 4

## Hedef

Bu dizin, kitabın 4. bölümündeki laboratuvar çalışmalarının (Laboratuvar 4.1: Dosya sistemini keşfetmek ve bütünlük izleme) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `butunluk.sh` | Bölüm 4: Basit dosya bütünlüğü denetimi (AIDE'nin elle yapılan küçük bir sürümü) |

## Adımlar

**Laboratuvar 4.1: Dosya sistemini keşfetmek ve bütünlük izleme**

Sunucu sanal makinenizde çalışın.

1. `/etc`, `/var/log`, `/tmp`, `/proc` ve `/dev` dizinlerinin her birinden üç dosya seçip `file` ve `stat` çıktılarını kaydedin. Hangi dosyalar gerçek disk dosyası, hangileri çekirdeğin ürettiği sanal dosyalardır?
2. Bir dosya için sabit bağ (hard link) ve sembolik bağ oluşturun; `ls -li` ile inode numaralarını karşılaştırın. Orijinal dosyayı sildiğinizde her bağa ne olduğunu gözlemleyin.
3. `find` ile şunları bulun ve çıktıları kaydedin: son 24 saatte değişen `/etc` dosyaları, 10 MB'tan büyük dosyalar, herkesin yazabildiği dizinler (`-perm -o+w -type d`).
4. **Bütünlük temeli:** `/etc` dizinindeki tüm dosyaların SHA-256 özetlerini `sha256sum` ile bir dosyaya kaydedin (`sudo find /etc -type f -exec sha256sum {} + > temel.txt`). Ardından bir yapılandırma dosyasında küçük bir değişiklik yapıp `sha256sum -c --quiet temel.txt` ile değişikliği tespit edin. Bu, Bölüm 12'deki AIDE'nin ve Bölüm 38'deki Python bütünlük izleyicisinin elle yapılan halidir.
5. `tar -czf` ile `/etc` dizininin bir yedeğini alın, arşivin özetini hesaplayın ve arşivi farklı bir dizine açarak içeriği doğrulayın.

## Teslim

`labs/bolum-04/` dizinine bütünlük denetimini otomatikleştiren `butunluk.sh` betiğinizi (Bölüm 10'da geliştireceksiniz) ve gözlemlerinizi içeren `NOTLAR.md` dosyasını ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 10'da Bash betik yazmayı öğrendikten sonra bu laboratuvara dönün ve adımları bir betiğe dönüştürün.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
