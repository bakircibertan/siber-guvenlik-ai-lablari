# Bölüm 18: DNS: İnternetin Adres Defteri

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 18

## Hedef

Bu dizin, kitabın 18. bölümündeki laboratuvar çalışmalarının (Laboratuvar 18.1: DNS trafiğini izleme ve şüpheli sorgu tespiti) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `dns_analiz.py` | Bölüm 18: DNS sorgu loglarında tünelleme ve DGA şüphesi taşıyan sorguları işaretlemek. |
| `test_b18_dns.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-18 -q`

## Adımlar

**Laboratuvar 18.1: DNS trafiğini izleme ve şüpheli sorgu tespiti**

1. Bölüm 16'daki laboratuvar ağınızda `gecit` makinesine `unbound` kurarak kendi özyinelemeli çözümleyicinizi çalıştırın; yalnızca `10.10.0.0/24` ağına hizmet versin. `istemci`nin DNS sunucusunu `10.10.0.1` yapın.
2. `unbound`'da sorgu loglamayı açın (`log-queries: yes`).
3. `istemci`den normal web gezintisi yapın; ardından bir döngüyle rastgele, uzun alt alan adlarına sorgular gönderin (`for i in $(seq 50); do dig +short $(head -c 20 /dev/urandom | base32 | tr -d '=' | tr A-Z a-z).ornek.example; done`).
4. `gecit`te logları analiz edin: Sorguları uzunluğa göre sıralayarak (`awk '{print length($0), $0}'`) veya depodaki hazır `labs/bolum-18/dns_analiz.py` programıyla entropilerini hesaplayarak şüpheli sorguları ayırabiliyor musunuz? (Programı çalıştırmanız yeterli; Python'u Bölüm 38'de öğreneceksiniz.)
5. `unbound`'a bir "engel listesi" ekleyerek belirli bir alan adının çözümlenmesini engelleyin ve `istemci`den test edin.

## Teslim

`labs/bolum-18/` dizinine DNS log analizi çıktınızı ve yüksek entropili sorguları işaretleyen kuralınızı ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
