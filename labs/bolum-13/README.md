# Bölüm 13: Ağ Temelleri ve Katmanlı Modeller

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 13

## Hedef

Bu dizin, kitabın 13. bölümündeki laboratuvar çalışmalarının (Laboratuvar 13.1: Bir isteğin katmanlarını görmek) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Adımlar

**Laboratuvar 13.1: Bir isteğin katmanlarını görmek**

1. `atolye` makinenizde Wireshark'ı kurun (`sudo apt install wireshark`; kurulumdaki "root olmayan kullanıcılar yakalasın mı?" sorusunun güvenlik anlamını Bölüm 6 ile ilişkilendirin).
2. Yakalamayı başlatın ve `curl http://example.com` çalıştırın. Yakaladığınız paketlerde Ethernet, IP, TCP ve HTTP başlıklarını bulun; her katmanın hangi adresi (MAC, IP, port, URL) taşıdığını bir tabloya yazın.
3. Aynı isteği `https://` ile yapın. Hangi katmanlar hâlâ okunabilir, hangisi şifreli?
4. `traceroute` (veya `tracepath`) ile example.com'a giden yolu çıkarın; kaç sıçrama olduğunu ve gecikmenin nerede arttığını not edin.
5. Bu bölümdeki "katmanlara göre saldırı haritası" tablosunu kendi cümlelerinizle yeniden yazın ve her katman için bir savunma ekleyin.

## Teslim

`labs/bolum-13/` dizinine katman tablonuzu ve ekran görüntülerinizi (kişisel IP ve MAC adreslerini maskeleyerek) ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
