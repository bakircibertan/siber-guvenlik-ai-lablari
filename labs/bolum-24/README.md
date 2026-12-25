# Bölüm 24: Güvenlik Duvarları, Segmentasyon, VPN ve Sıfır Güven

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 24

## Hedef

Bu dizin, kitabın 24. bölümündeki laboratuvar çalışmalarının (Laboratuvar 24.1: Sertleştirilmiş sunucu + WireGuard ile yönetim) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Adımlar

**Laboratuvar 24.1: Sertleştirilmiş sunucu + WireGuard ile yönetim**

1. `sunucu` makinesinde bu bölümdeki nftables kural setini, kendi ağınıza uyarlayarak uygulayın.
2. `atolye` ile `sunucu` arasında WireGuard tüneli kurun.
3. Kural setini değiştirin: SSH'a **yalnızca WireGuard arabiriminden** (`iifname "wg0"`) izin verin.
4. Test edin: `ssh ali@192.168.56.101` başarısız, `ssh ali@10.99.0.1` başarılı olmalı.
5. `atolye`den `nmap -sS -p- 192.168.56.101` ile tarayın. Hangi portlar görünüyor? WireGuard'ın UDP 51820 portu neden Nmap'te `open|filtered` görünür? (İpucu: WireGuard, geçerli bir anahtarla imzalanmamış paketlere cevap vermez.)
6. `journalctl -k | grep nft` ile taramanızın loglarda nasıl göründüğünü inceleyin.

## Teslim

`labs/bolum-24/` dizinine güvenlik duvarı kurallarınızı, WireGuard yapılandırma şablonlarınızı (**anahtarlar çıkarılmış olarak**) ve segmentasyon diyagramınızı ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
