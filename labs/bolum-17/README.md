# Bölüm 17: Taşıma Katmanı: TCP ve UDP

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 17

## Hedef

Bu dizin, kitabın 17. bölümündeki laboratuvar çalışmalarının (Laboratuvar 17.1: TCP'yi gözlemlemek) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Adımlar

**Laboratuvar 17.1: TCP'yi gözlemlemek**

1. Sunucuda `nc -l 9000` ile bir dinleyici başlatın, `atolye` makinesinden `nc sunucu-ip 9000` ile bağlanın; aynı anda Wireshark ile yakalayın. Üçlü el sıkışmayı, veri paketlerindeki sıra/onay numaralarını ve bağlantının dörtlü kapanışını bulun.
2. Dinleyiciyi kapatıp tekrar bağlanmayı deneyin: Kapalı bir porta bağlanma girişiminin yanıtı (RST) nasıl görünüyor? Sunucuda `sudo ufw deny 9000` ile portu filtreleyip tekrar deneyin: Fark ne? (Bölüm 23 ve 25'te bu farkı tarama sonuçlarını yorumlarken kullanacaksınız.)
3. `ss -tan` ile bağlantı durumlarını (`ESTAB`, `TIME-WAIT`, `LISTEN`) gözlemleyin.
4. Bu bölümdeki Python soket örneklerini çalıştırın; UDP ile aynı mesajı gönderip Wireshark'ta TCP ile karşılaştırın.
5. `tcpdump -i any -w lab17.pcap port 9000` ile yakaladığınız trafiği Wireshark'ta açın ve "Follow TCP Stream" ile konuşmayı yeniden oluşturun.

## Teslim

`labs/bolum-17/` dizinine el sıkışmanın açıklamalı ekran görüntüsünü ve gözlemlerinizi ekleyin. Paket yakalama dosyalarını depoya eklerken içinde kişisel veya kurumsal trafik bulunmadığından emin olun; yalnızca laboratuvar trafiği.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
