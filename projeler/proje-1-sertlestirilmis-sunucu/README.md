# Proje 1: Sertleştirilmiş Sunucu ve Denetim Raporu

**Kısım I bitirme projesi (Bölüm 12)** · Seviye: Temel · Süre: 15-20 saat

## Senaryo
Küçük bir şirketin internete açık Ubuntu sunucusunu devraldınız. Göreviniz onu bilinen iyi uygulamalara göre sertleştirmek ve yapılanları yönetime ölçülebilir biçimde göstermek.

## Görevler
1. `sunucu` makinesini klonlayın; Lynis ile başlangıç puanını ölçün (`lynis-once.txt`).
2. Bölüm 12'deki 10 adımı uygulayın; her değişikliği `DEGISIKLIK-GUNLUGU.md` dosyasına *ne / neden / nasıl geri alınır* biçiminde yazın.
3. `labs/bolum-10/denetim.sh` betiğinizi genişletin ve çalıştırın (JSON satırı çıktısı).
4. `atolye`den saldırgan gibi davranın: parola ile SSH, `nmap` taraması, yetkisiz kullanıcıyla `/etc/shadow` okuma. Her denemenin hangi logda nasıl göründüğünü kanıtlayın.
5. Lynis'i yeniden çalıştırın (`lynis-sonra.txt`).
6. `RAPOR.md`: yönetici özeti, uygulanan kontroller, önce/sonra tablosu, kalan riskler, öneriler.

## Teslim edilecek dosyalar
```
RAPOR.md  DEGISIKLIK-GUNLUGU.md  lynis-once.txt  lynis-sonra.txt  denetim.sh  kanitlar/
```

## Puanlama (100)
| Ölçüt | Puan | "Mükemmel" ne demek? |
|---|---|---|
| Sertleştirme kapsamı | 25 | 10 adımın tamamı uygulanmış; her biri doğrulanmış (komut + çıktı) |
| Değişiklik yönetimi | 15 | Her değişiklik için gerekçe ve geri alma yolu var |
| Denetim otomasyonu | 20 | Betik `shellcheck` temiz, idempotent, makine okunur çıktı üretiyor |
| Saldırı ve log kanıtı | 20 | Her saldırı denemesi ilgili log satırıyla eşleştirilmiş; fail2ban davranışı gösterilmiş |
| Rapor kalitesi | 20 | Teknik olmayan biri yönetici özetinden riski anlayabiliyor; kalan riskler dürüstçe yazılmış |
