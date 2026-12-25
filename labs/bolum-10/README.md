# Bölüm 10: Bash Betik Programlama

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 10

## Hedef

Bu dizin, kitabın 10. bölümündeki laboratuvar çalışmalarının (Laboratuvar 10.1: Bash ile güvenlik otomasyonu) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `denetim.sh` | Bölüm 10: Linux güvenlik denetim betiği (JSON satırları çıktısı) |

## Adımlar

**Laboratuvar 10.1: Bash ile güvenlik otomasyonu**

1. Bu bölümdeki **güvenli yedekleme** ve **güvenlik denetim** betiklerini yazın, `shellcheck` ile denetleyin (`sudo apt install shellcheck`) ve tüm uyarıları düzeltin.
2. Denetim betiğini, sonuçlarını hem ekrana hem de JSON satırları biçiminde bir dosyaya yazacak şekilde genişletin; her kontrol için `{"kontrol": ..., "sonuc": "GECTI|KALDI", "ayrinti": ...}` satırı üretin.
3. Betiğe en az beş yeni kontrol ekleyin: parolasız hesaplar, `PermitRootLogin` ayarı, dinleyen servisler, son 24 saatteki başarısız SSH girişleri, otomatik güncellemelerin durumu.
4. Betiği Bölüm 6 ve 7'deki laboratuvarlarda bilerek oluşturduğunuz "hatalar" (SUID bitli kopyalar, herkesin yazabildiği cron betikleri) olan bir anlık görüntüde çalıştırıp hepsini yakaladığını doğrulayın; sonra temiz bir anlık görüntüde yanlış alarm üretmediğini doğrulayın.
5. Betiği bir systemd zamanlayıcısıyla (timer) günlük çalışacak şekilde ayarlayın.

## Teslim

`labs/bolum-10/` dizinine `denetim.sh`, örnek JSON çıktısı ve kullanım talimatlarını içeren bir README ekleyin. Bu betik, Kısım I bitirme projesinin temel parçası olacak.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
