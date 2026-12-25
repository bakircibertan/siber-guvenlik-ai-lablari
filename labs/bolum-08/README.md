# Bölüm 8: Paket Yönetimi ve Yazılım Tedarik Zinciri

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 8

## Hedef

Bu dizin, kitabın 8. bölümündeki laboratuvar çalışmalarının (Laboratuvar 8.1: Paket güvenliği ve Docker kurulumu) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `paket_envanteri.sh` | Bölüm 8: Paket envanteri. Kurulu paket sayısını ve bekleyen güncellemeleri tarihli bir dosyaya yazar. |

## Adımlar

**Laboratuvar 8.1: Paket güvenliği ve Docker kurulumu**

1. `apt-cache policy openssh-server` ve `apt changelog openssh-server | head -40` ile kurulu sürümü, depoyu ve son güvenlik düzeltmelerini inceleyin.
2. `/etc/apt/sources.list.d/` ve `/etc/apt/keyrings/` (veya `/usr/share/keyrings/`) dizinlerini inceleyin: Hangi depolar hangi anahtarlarla doğrulanıyor?
3. `unattended-upgrades` paketini kurup yalnızca güvenlik güncellemelerini otomatik kuracak şekilde yapılandırın; `sudo unattended-upgrade --dry-run --debug` ile test edin.
4. **Docker'ı resmî depodan kurun.** Bu kitabın Kısım III ve sonrasındaki birçok laboratuvarı Docker kullanır. Docker'ın resmî belgelerindeki Ubuntu kurulum adımlarını izleyin; ama komutları kopyalayıp yapıştırmadan önce her adımın ne yaptığını not edin: GPG anahtarının nereye indirildiğini, depo satırındaki `signed-by` seçeneğinin anlamını ve hangi paketlerin kurulduğunu. Kurulumdan sonra `docker run --rm hello-world` ile test edin.
5. Kullanıcınızı `docker` grubuna eklemeyi düşünüyorsanız Bölüm 6'yı ve Bölüm 36'daki uyarıyı okuyun: `docker` grubu fiilen root yetkisi demektir. Laboratuvar makinesinde kabul edilebilir; üretim sunucusunda değildir. Kararınızı ve gerekçenizi yazın.
6. Önce `dpkg -l | grep -c '^ii'` ile kurulu paket sayısını, `apt list --upgradable` ile bekleyen güncellemeleri tek tek görün. Sonra depodaki hazır `labs/bolum-08/paket_envanteri.sh` betiğini çalıştırın (`chmod +x paket_envanteri.sh && ./paket_envanteri.sh`). Betik bu iki komutu çalıştırıp sonucu tarihli bir dosyaya yazar. Betik yazmayı Bölüm 10'da öğreneceksiniz; şimdilik her satırın yanındaki açıklamayı okuyup ne yaptığını anlamanız yeterli.

## Teslim

`labs/bolum-08/` dizinine paket envanteri çıktınızı ve Docker kurulumunun her adımını açıklayan `docker-kurulumu.md` notunu ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 10'da Bash betik yazmayı öğrendikten sonra bu laboratuvara dönün ve adımları bir betiğe dönüştürün.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
