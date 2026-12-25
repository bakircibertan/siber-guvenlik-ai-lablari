# Bölüm 22: Kablosuz Ağlar ve Güvenliği

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 22

## Hedef

Bu dizin, kitabın 22. bölümündeki laboratuvar çalışmalarının (Laboratuvar 22.1: Kendi kablosuz ağınızın güvenlik denetimi) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump. Fiziksel bir USB kablosuz adaptör (monitör modu destekli) ve size ait bir erişim noktası.

## Adımlar

**Laboratuvar 22.1: Kendi kablosuz ağınızın güvenlik denetimi**

Bu laboratuvarı **yalnızca kendi** modeminizde ve ağınızda yapın. Başkalarının kablosuz ağlarını dinlemek veya onlara bağlanmaya çalışmak suçtur (Bölüm 37).

1. Modeminizin yönetim arayüzüne girin ve bu bölümdeki kontrol listesini uygulayın: varsayılan yönetici parolası değiştirildi mi, güvenlik kipi WPA3 veya en azından WPA2-AES mi, WPS kapalı mı, yazılım güncel mi, misafir ağı ayrı mı?
2. Kablosuz kartı olan Linux bir bilgisayarda (sanal makinelerde kablosuz kart genellikle görünmez; bir USB kablosuz adaptör veya ana makinenizi kullanın) `nmcli dev wifi list` (veya `iw dev wlan0 scan` ile) çevredeki ağları listeleyin; yalnızca **yayınlanan** bilgileri (SSID, kanal, sinyal, güvenlik kipi) not edin. Hangi ağlar WEP veya açık (şifresiz) çalışıyor?
3. Ev ağınızdaki cihazları `nmap -sn 192.168.1.0/24` ile listeleyin (yalnızca kendi ağınızda); tanımadığınız cihaz var mı? IoT cihazlarınızın hangi portları açık?
4. IoT cihazlarınızı misafir ağına veya ayrı bir ağa taşımanın mümkün olup olmadığını araştırın; Bölüm 24'teki segmentasyon ilkesiyle ilişkilendirin.
5. Bulgularınızı ve yaptığınız değişiklikleri önce/sonra tablosu halinde yazın.

## Teslim

`labs/bolum-22/` dizinine kontrol listesi şablonunuzu ve **anonimleştirilmiş** önce/sonra tablosunu ekleyin. SSID, MAC adresi, konum veya parola bilgisi paylaşmayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
