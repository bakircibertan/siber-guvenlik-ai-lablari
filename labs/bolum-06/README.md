# Bölüm 6: Kullanıcılar, Gruplar ve İzinler

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 6

## Hedef

Bu dizin, kitabın 6. bölümündeki laboratuvar çalışmalarının (Laboratuvar 6.1: Mini güvenlik denetimi) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `izin_denetimi.sh` | Bölüm 6: Kullanıcı ve izin denetimi |

## Adımlar

**Laboratuvar 6.1: Mini güvenlik denetimi**

`sunucu` sanal makinenizde root olarak aşağıdaki "hataları" bilerek oluşturun (bir anlık görüntü aldıktan sonra!):

1. UID'si 0 olan `yedek` adlı ikinci bir kullanıcı ekleyin.
2. `/opt/bakim.sh` adlı, herkesin yazabildiği (`777`) bir betik oluşturun.
3. `/usr/bin/find` dosyasının bir kopyasını `/var/tmp/.f` olarak oluşturup SUID root yapın.
4. `veli` kullanıcısını `docker` grubuna ekleyin (Docker kurulu değilse grubu oluşturun).

Sonra `atolye` makinenizde bir "denetim betiği" taslağı yazın (Bölüm 10'da betiklere döneceğiz; şimdilik komut listesi yeterli): Bu dört sorunu tespit edecek komutları yazın ve sunucuda çalıştırın. Hepsini buldunuz mu? Bittikten sonra anlık görüntüye geri dönün.

## Teslim

`labs/bolum-06/` dizinine denetim komutlarınızı ve bulduğunuz her yanlış yapılandırma için "bulgu–risk–düzeltme" tablosunu ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 10'da Bash betik yazmayı öğrendikten sonra bu laboratuvara dönün ve adımları bir betiğe dönüştürün.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
