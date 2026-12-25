# Bölüm 23: Ağ Analiz Araçları: ping'den Wireshark'a

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 23

## Hedef

Bu dizin, kitabın 23. bölümündeki laboratuvar çalışmalarının (Laboratuvar 23.1: Kablodaki parolalar, Laboratuvar 23.2: Bir pcap dosyasından olay çıkarmak) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Adımlar

**Laboratuvar 23.1: Kablodaki parolalar**

1. `sunucu` makinesine bir FTP sunucusu kurun (`sudo apt install vsftpd`) ve `deneme` adlı bir test kullanıcısı oluşturun (gerçek parolalarınızdan hiçbirini kullanmayın).
2. `sunucu`da Nginx'e basit bir HTTP Basic kimlik doğrulamalı sayfa ekleyin (`htpasswd` ile).
3. `atolye`de Wireshark'ı `enp0s8` (laboratuvar ağı) arabiriminde başlatın.
4. `atolye`den FTP ile bağlanıp oturum açın, ardından `curl -u deneme:Test1234 http://192.168.56.101/gizli/` ile HTTP Basic sayfasına erişin.
5. Wireshark'ta `ftp` filtresiyle `USER` ve `PASS` komutlarını bulun. Sonra `http.authorization` filtresiyle HTTP başlığını bulun ve Wireshark'ın Base64'ü nasıl çözdüğüne bakın.
6. Aynı denemeyi SFTP (`sftp deneme@192.168.56.101`) ve kendi PKI'nizle kurduğunuz HTTPS (Laboratuvar 21.1) ile tekrarlayın. Wireshark'ta ne görüyorsunuz?
7. Gözlemlerinizi kısa bir notla özetleyin: Bölüm 14'teki ARP zehirlemesiyle birleştiğinde, düz metin protokoller bir kurumda ne anlama gelir?

**Laboratuvar 23.2: Bir pcap dosyasından olay çıkarmak**

İnternette güvenlik eğitimleri için hazırlanmış örnek pcap dosyaları bulunur (Wireshark'ın kendi örnek yakalamaları ve zararlı yazılım trafiği analizi alıştırmaları sunan eğitim siteleri gibi). Zararlı yazılım içeren pcap dosyalarını yalnızca yalıtılmış bir sanal makinede açın ve dışa aktardığınız dosyaları **asla çalıştırmayın**.

Seçtiğiniz bir alıştırma dosyasında şu soruları cevaplayın:

1. Yakalamada hangi iç IP adresleri var? Hangisi kurban olabilir?
2. Kurban hangi alan adlarına DNS sorgusu yaptı? Şüpheli görünen var mı?
3. HTTP üzerinden indirilen dosyalar var mı? (Export Objects) Özet değerlerini hesaplayın.
4. Olağandışı hacimde veya düzenli aralıklarla tekrarlanan (beaconing) bir bağlantı var mı? (Conversations ve I/O Graph)
5. Bulgularınızı zaman çizelgesi halinde, bir olay müdahale raporunun "teknik bulgular" bölümü gibi yazın.

## Teslim

`labs/bolum-23/` dizinine pcap analiz notlarınızı ve kullandığınız Wireshark filtrelerini ekleyin. Yalnızca kendi laboratuvarınızda üretilmiş, kişisel veri içermeyen pcap dosyalarını paylaşın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
