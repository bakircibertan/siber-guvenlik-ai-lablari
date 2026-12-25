# Bölüm 25: Ağ Saldırıları, Saldırı Tespiti ve Ağ Güvenliği İzleme

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 25

## Hedef

Bu dizin, kitabın 25. bölümündeki laboratuvar çalışmalarının (Laboratuvar) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump. Suricata ve Zeek (Bölüm 25'teki kurulum).

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `isaret_analizi.py` | Bölüm 25: Zeek conn.log benzeri kayıtlardan düzenli "işaret verme" (beacon) tespiti. |
| `isaret_uret.py` | Bölüm 25 (Proje 2): Laboratuvar için zararsız bir "işaret" (beacon) trafiği üretir. |
| `test_b25_isaret.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-25 -q`

## Adımlar

**Kısım II bitirme projesi: Ağ güvenliği izleme laboratuvarı ve saldırı senaryosu**

Bölüm 16'daki laboratuvar ağınızı genişletin:

1. `gecit` makinesine Suricata ve Zeek kurun; `labnet` arabirimini izlesinler.
2. `istemci` ağına Bölüm 21'deki HTTPS sunucunuzu ve kasıtlı olarak zafiyetli bir web uygulaması (OWASP Juice Shop; yalnızca iç ağda) ekleyin.
3. Bir "saldırgan" makinesinden şu senaryoyu uygulayın: Nmap ile keşif → web uygulamasına dizin taraması ve birkaç saldırı isteği → hedef makineden düzenli aralıklarla dış bir adrese bağlanan basit bir "işaret" betiği (depodaki hazır `labs/bolum-25/isaret_uret.py`; her 30 saniyede bir HTTP isteği gönderir) → büyük bir dosyanın dışarı gönderilmesi.
4. Her aşamanın Suricata alarmlarında ve Zeek loglarında nasıl göründüğünü belgeleyin. Görünmeyen aşamalar için kendi Suricata kurallarınızı veya Zeek analizlerinizi yazın.
5. İşaret verme davranışını `conn.log` üzerinden tespit eden bir analiz yapın (bağlantılar arası sürelerin ortalaması ve standart sapması).
6. Her şeyi bir "olay raporu" ve bir "tespit mühendisliği raporu" olarak yazın: Hangi aşama nasıl tespit edildi, hangi kurallar eklendi, hangi kör noktalar kaldı?

Bu proje, Kısım IV'te makine öğrenmesi modellerinize vereceğiniz verinin de kaynağı olacak.

## Teslim

`projeler/proje-2-ag-izleme/` dizinine olay raporunuzu, tespit mühendisliği raporunuzu, yazdığınız Suricata kurallarını ve işaret verme analizi betiğinizi ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
