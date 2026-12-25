# Bölüm 35: Olay Müdahalesi ve Adli Bilişim

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 35

## Hedef

Bu dizin, kitabın 35. bölümündeki laboratuvar çalışmalarının (Laboratuvar 35.1: Disk imajı, silinmiş dosya kurtarma ve zaman çizelgesi) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `kanit_lab.sh` | Bölüm 35: Bir dosyayı disk gibi kullanarak silinmiş dosya kurtarma laboratuvarı (root gerekir) |

## Adımlar

**Laboratuvar 35.1: Disk imajı, silinmiş dosya kurtarma ve zaman çizelgesi**

Bu laboratuvar, gerçek bir disk yerine bir dosyayı disk gibi kullanır.

1. Sanal bir disk oluşturup biçimlendirin ve bağlayın:

```bash
$ dd if=/dev/zero of=kanit.img bs=1M count=64
$ mkfs.ext4 -q kanit.img
$ mkdir -p /tmp/kanit && sudo mount -o loop kanit.img /tmp/kanit
$ echo "Gizli proje planı: Kod adı ANKA" | sudo tee /tmp/kanit/plan.txt
$ echo "Normal belge" | sudo tee /tmp/kanit/not.txt
$ sync                               # verinin diske gerçekten yazılmasını sağlar
$ sudo rm /tmp/kanit/plan.txt && sync && sudo umount /tmp/kanit
$ sha256sum kanit.img | tee kanit.img.sha256
```

İlk `sync` önemlidir: ext4 yazmaları geciktirir (delayed allocation); dosya diske yazılmadan silinirse, verisi diske hiç ulaşmaz ve kurtarılacak bir şey kalmaz.

2. **Sleuth Kit** (`sudo apt install sleuthkit`) ve `debugfs` ile inceleyin:

```bash
$ fls -r -d kanit.img               # yalnızca silinmiş girdileri listeler ('*' ile işaretli)
$ debugfs -R "stat <12>" kanit.img  # plan.txt'nin inode'u (12): boyut 0, Links 0, dtime dolu
$ icat kanit.img 12                 # inode üzerinden içerik: boş döner
$ strings kanit.img | grep -i anka  # ham veride arama
 ANKA
```

İnode üzerinden içerik neden gelmedi? ext4, silme sırasında inode'daki boyutu ve blok işaretçilerini (extent) sıfırlar; ama `dtime` (silinme zamanı) alanı silinmenin **ne zaman** olduğunu gösterir. Verinin kendisi ise üzerine yazılana kadar ham diskte kalır; `strings` aramasının işe yaramasının nedeni budur. (`strings` çıktısındaki eksik "Gizli proje planı" kısmı, Türkçe karakterlerin ASCII dışında olmasından kaynaklanır; `strings -e S` deneyin.) Gerçek incelemelerde bu tür "ham veri oyması" (data carving) için foremost, PhotoRec ve bulk_extractor gibi araçlar kullanılır.

3. İncelemeden sonra özeti tekrar hesaplayıp ilk özetle karşılaştırın. İnceleme sırasında imajı değiştirdiniz mi?
4. **Autopsy** (Sleuth Kit'in grafik arayüzü) ile aynı imajı açıp silinmiş dosyaları ve zaman çizelgesini görsel olarak inceleyin.
5. **Bellek analizi:** Volatility projesinin ve çeşitli eğitim kurumlarının yayımladığı, eğitim amaçlı **örnek bellek imajlarından** birini indirin (gerçek kişisel veri içermeyen, analiz eğitimi için hazırlanmış imajlar). `pslist`, `pstree`, `netscan` ve `malfind` eklentilerini çalıştırıp şüpheli süreçleri belirleyin.
6. **Masa başı tatbikatı:** Bir arkadaşınızla şu senaryoyu oynayın: "Pazartesi 08:30. Muhasebe biriminden üç kişi dosyalarının açılmadığını ve uzantılarının `.kilitli` olduğunu söylüyor." PICERL adımlarına göre ilk iki saatte neler yapılacağını, kimin karar vereceğini ve kimlere bildirim yapılacağını yazın.

## Teslim

`labs/bolum-35/` dizinine delil zinciri formunuzu, zaman çizelgenizi ve masa başı tatbikatı notlarınızı ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-35`.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
