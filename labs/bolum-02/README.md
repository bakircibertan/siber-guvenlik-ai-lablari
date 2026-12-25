# Bölüm 2: Linux'a Giriş ve Laboratuvar Kurulumu

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 2

## Hedef

Bu dizin, kitabın 2. bölümündeki laboratuvar çalışmalarının (Laboratuvar 2.1: Kitap boyunca kullanacağınız laboratuvarı kurun) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2. VirtualBox veya VMware; en az 8 GB RAM önerilir.

## Adımlar

**Laboratuvar 2.1: Kitap boyunca kullanacağınız laboratuvarı kurun**

1. Bu bölümdeki adımlarla iki sanal makine kurun: `atolye` (Ubuntu Desktop) ve `sunucu` (Ubuntu Server). Her ikisinde de birinci ağ kartı NAT, ikinci ağ kartı "Yalnızca ana makine" (host-only) olsun.
2. İndirdiğiniz ISO dosyasının SHA-256 özetini resmî `SHA256SUMS` dosyasıyla karşılaştırın; komutu ve çıktısını kaydedin.
3. Her iki makinede `ip a` çalıştırıp host-only ağdaki IP adreslerini not edin; `atolye` makinesinden `sunucu`ya `ping` atın.
4. Her iki makinede güncellemeleri kurun ve "temiz-kurulum" adlı bir anlık görüntü alın.
5. Bir laboratuvar defteri başlatın: GitHub'da **özel** (private) bir depo oluşturun (`siber-lab-defteri` gibi) ve ilk kayda makinelerin adlarını, kaynaklarını, IP adreslerini ve aldığınız anlık görüntüleri yazın. Bu defteri kitap boyunca tutacaksınız.
6. İleri adım: Aynı ortamı Ek A'daki `Vagrantfile` ile kod olarak kurmayı deneyin; elle kurulumla karşılaştırın.

## Teslim

`labs/bolum-02/` dizinine ağ yapılandırmanızı gösteren bir diyagram (metin veya resim) ve ISO doğrulama çıktısını ekleyin. Kişisel IP adresi, kullanıcı adı veya parola gibi bilgileri depoya koymayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 10'da Bash betik yazmayı öğrendikten sonra bu laboratuvara dönün ve adımları bir betiğe dönüştürün.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
