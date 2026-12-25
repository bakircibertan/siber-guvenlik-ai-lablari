# Bölüm 16: Yönlendirme ve NAT

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 16

## Hedef

Bu dizin, kitabın 16. bölümündeki laboratuvar çalışmalarının (Laboratuvar 16.1: Kendi NAT yönlendiricinizi kurun) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Adımlar

**Laboratuvar 16.1: Kendi NAT yönlendiricinizi kurun**

1. `gecit` adlı bir Ubuntu Server sanal makinesine iki ağ kartı verin: 1. kart NAT (internet), 2. kart "iç ağ" (`labnet`).
2. `gecit`te 2. karta `10.10.0.1/24` adresini verin, IP yönlendirmeyi kalıcı olarak açın (`/etc/sysctl.d/`) ve yukarıdaki nftables maskeleme kuralını ekleyin.
3. `istemci` adlı ikinci bir makineyi yalnızca `labnet` iç ağına bağlayın; `10.10.0.20/24` adresini ve varsayılan ağ geçidi olarak `10.10.0.1`'i verin. DNS sunucusu olarak `1.1.1.1` kullanın.
4. `istemci`den `ping 1.1.1.1` ve `curl https://example.com` çalıştırın. Çalışıyor mu?
5. `gecit`te `sudo conntrack -L` ve `sudo tcpdump -n -i enp0s3` ile çevirinin nasıl gerçekleştiğini gözlemleyin: `istemci`nin adresi dışarıda nasıl görünüyor?
6. Bu laboratuvar ağı, Kısım II'nin geri kalanındaki birçok deneyin temeli olacak; anlık görüntü alın.

## Teslim

`labs/bolum-16/` dizinine `gecit` makinesinin nftables kurallarını, yönlendirme tablosunu ve laboratuvar ağ diyagramını ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
