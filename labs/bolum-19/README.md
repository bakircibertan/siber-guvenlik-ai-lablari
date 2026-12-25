# Bölüm 19: DHCP, NTP, E-posta ve Diğer Ağ Servisleri

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 19

## Hedef

Bu dizin, kitabın 19. bölümündeki laboratuvar çalışmalarının (Laboratuvar 19.1: E-posta kimlik doğrulamasını incelemek) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Adımlar

**Laboratuvar 19.1: E-posta kimlik doğrulamasını incelemek**

1. Kendi e-posta hesabınıza gelen bir iletinin tam başlıklarını ("orijinali göster") açın; `Received`, `Authentication-Results`, `DKIM-Signature` ve `Return-Path` alanlarını bulun ve iletinin izlediği yolu baştan sona yazın.
2. `dig TXT` ile üç büyük kurumun (bankalar, e-posta sağlayıcıları) SPF ve `_dmarc` kayıtlarını sorgulayın; politikaları (`-all`, `~all`, `p=reject`, `p=none`) karşılaştırın. Hangisi sahtecilik girişimlerine karşı daha korumalı?
3. Bir DKIM imzasındaki `s=` (seçici) ve `d=` alanlarını kullanarak ilgili açık anahtarı DNS'ten sorgulayın (`dig TXT seçici._domainkey.alanadi`).
4. Sunucu makinenizde `chrony` kullanarak saat eşitlemesini yapılandırın; `chronyc tracking` çıktısını yorumlayın. Saatin bilerek 10 dakika geri alındığı bir durumda TLS bağlantılarına ve Bölüm 32'deki Kerberos'a ne olacağını not edin.
5. İleri adım: Laboratuvar ağınızda bir `dnsmasq` DHCP sunucusu kurun ve bir istemcinin adres alma sürecini (DORA) Wireshark'ta gözlemleyin.

## Teslim

`labs/bolum-19/` dizinine SPF/DMARC karşılaştırma tablonuzu ve bir e-posta başlığının açıklamalı analizini ekleyin (kişisel e-posta adreslerini ve IP'leri maskeleyerek).

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
