# Bölüm 12: Linux Güvenliği ve Sertleştirme

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 12

## Hedef

Bu dizin, kitabın 12. bölümündeki laboratuvar çalışmalarının (Laboratuvar) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Adımlar

**Kısım I bitirme projesi: Sertleştirilmiş sunucu ve denetim raporu**

`sunucu` sanal makinenizin bir kopyasını (klonunu) alın.

1. Lynis ile başlangıç puanını ölçün ve raporu kaydedin.
2. Bu bölümdeki 10 adımı uygulayın. Her adımda ne yaptığınızı ve neden yaptığınızı bir değişiklik günlüğüne yazın.
3. Bölüm 10'daki denetim betiğinizi genişletilmiş haliyle çalıştırın.
4. Bir "saldırgan" olarak (`atolye` makinenizden): SSH'a parola ile bağlanmayı deneyin, port taraması yapın (`nmap` ile; Bölüm 23'te ayrıntılı göreceksiniz), bir kullanıcı olarak `/etc/shadow`'u okumaya çalışın. Bu denemelerin her biri hangi loglarda, nasıl göründü? fail2ban devreye girdi mi?
5. Lynis'i tekrar çalıştırın.
6. Hepsini, "önce/sonra" karşılaştırması içeren profesyonel bir rapor halinde GitHub'a yükleyin. Rapor; yönetici özeti, uygulanan kontroller, kalan riskler ve öneriler bölümlerini içersin.

## Teslim

`projeler/proje-1-sertlestirilmis-sunucu/` dizinine raporunuzu, değişiklik günlüğünüzü, Lynis önce/sonra çıktılarını ve denetim betiğinizi ekleyin. Ayrıntılı ölçütler deponun README dosyasındadır.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
