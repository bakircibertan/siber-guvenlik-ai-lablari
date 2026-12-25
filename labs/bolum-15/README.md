# Bölüm 15: IP Adresleme ve Alt Ağlar

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 15

## Hedef

Bu dizin, kitabın 15. bölümündeki laboratuvar çalışmalarının (Laboratuvar 15.1: Alt ağ hesaplayıcı ve adres planı) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `altag.py` | Bölüm 15: Alt ağ hesaplayıcı. |
| `test_b15_altag.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-15 -q`

## Adımlar

**Laboratuvar 15.1: Alt ağ hesaplayıcı ve adres planı**

1. Bu bölümdeki alt ağ hesabını kâğıt üzerinde beş farklı adres için (`10.0.0.0/22`, `172.16.5.130/27`, `192.168.10.0/26`, `192.168.1.77/29`, `100.64.0.0/10`) yapın.
2. Depodaki hazır `labs/bolum-15/altag.py` alt ağ hesaplayıcısını çalıştırın (Python'u Bölüm 38'de öğreneceksiniz; şimdilik çalıştırmanız yeterli, Kısım IV'ten sonra geri dönüp kendiniz yazın) ve elle yaptığınız hesapları doğrulayın.
3. Hayali bir kurum için bir **adres planı** hazırlayın: 120 kullanıcılı ofis, 30 sunuculu veri merkezi, misafir Wi-Fi, 10 cihazlı yönetim ağı ve IoT kameraları. VLSM ile en verimli bölmeyi yapın ve her ağ için ağ adresi, maske, ağ geçidi ve yayın adresini tablolaştırın. Bu planı Bölüm 24'teki segmentasyon laboratuvarında kullanacaksınız.
4. Sunucu makinenizde `ip addr`, `ip route` ve `ip -6 addr` çıktılarını yorumlayın; IPv6 bağlantı-yerel adresinin MAC adresinizden türetilip türetilmediğini kontrol edin.
5. `ping -M do -s` ile bağlantınızın MTU değerini bulun.

## Teslim

`labs/bolum-15/` dizinine elle hesaplarınızı, hesaplayıcının doğrulama çıktılarını ve adres planı tablonuzu ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
