# Bölüm 14: Fiziksel Katman ve Veri Bağı Katmanı

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 14

## Hedef

Bu dizin, kitabın 14. bölümündeki laboratuvar çalışmalarının (Laboratuvar 14.1: ARP'yi gözlemlemek ve zehirlemeyi tespit etmek) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Adımlar

**Laboratuvar 14.1: ARP'yi gözlemlemek ve zehirlemeyi tespit etmek**

Bu laboratuvarı yalnızca VirtualBox **iç ağ** (internal network) modundaki kendi sanal makineleriniz arasında yapın.

1. Aynı iç ağa üç sanal makine bağlayın: `istemci`, `gecit` (yönlendirici rolünde) ve `saldirgan`. Statik IP adresleri verin.
2. `istemci`de `ip neigh` ile ARP önbelleğini ve `sudo tcpdump -n -e arp` ile ARP trafiğini izleyin; `gecit`e ping atarak ARP istek-yanıt döngüsünü gözlemleyin.
3. `istemci`ye `arpwatch` kurun.
4. `saldirgan` makinesinde bir ARP zehirleme aracı kullanarak `istemci` ile `gecit` arasına girin.
5. `istemci`de: `ip neigh` çıktısı nasıl değişti? `arpwatch` ne logladı? `gecit`in MAC adresi neden `saldirgan`ın MAC adresiyle aynı görünüyor?
6. Sonuçlarınızı, bir kurumda bu saldırıyı hangi savunmaların önleyeceğini anlatan kısa bir notla birlikte yazın.

## Teslim

`labs/bolum-14/` dizinine ARP tablolarınızın önce/sonra çıktılarını, Wireshark gözlemlerinizi ve yazdığınız tespit komutunu ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
