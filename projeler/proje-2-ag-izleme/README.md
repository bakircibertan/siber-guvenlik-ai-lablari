# Proje 2: Ağ Güvenliği İzleme Laboratuvarı ve Saldırı Senaryosu

**Kısım II bitirme projesi (Bölüm 25)** · Seviye: Temel-orta · Süre: 20-30 saat

## Senaryo
`gecit` makinesi iki ağ arasında yönlendirici ve sensör olarak çalışıyor. Bir saldırı zincirini kendiniz uygulayıp her aşamanın ağ izlerinde görünür olup olmadığını ölçeceksiniz.

## Görevler
1. `gecit` üzerinde Suricata ve Zeek'i kurun; iç ağ arabirimini izlesinler.
2. İç ağa HTTPS sunucunuzu (Bölüm 21) ve Juice Shop'u (yalnızca iç ağ) ekleyin.
3. Saldırı zinciri: Nmap keşfi → dizin taraması ve saldırı istekleri → 30 saniyede bir dışarı bağlanan işaret (beacon) betiği → büyük dosya sızdırma.
4. Her aşamanın Suricata alarmlarında ve Zeek loglarında görünümünü belgeleyin; görünmeyenler için kural yazın (`kurallar/yerel.rules`).
5. `labs/bolum-25/isaret_analizi.py` ile `conn.log` üzerinde işaret tespiti yapın.
6. `OLAY-RAPORU.md` (`sablonlar/olay-raporu.md`) ve `TESPIT-MUHENDISLIGI.md` yazın.

## Teslim edilecek dosyalar
```
OLAY-RAPORU.md  TESPIT-MUHENDISLIGI.md  kurallar/yerel.rules  isaret_analizi.py  kanitlar/ (anonimleştirilmiş log parçaları)
```
PCAP dosyalarını depoya koymayın (`.gitignore`); yalnızca ilgili kısaltılmış çıktıları ekleyin.

## Puanlama (100)
| Ölçüt | Puan | "Mükemmel" ne demek? |
|---|---|---|
| Sensör kurulumu | 15 | Suricata ve Zeek doğru arabirimde, kural güncellemesiyle çalışıyor |
| Saldırı zinciri | 15 | Dört aşama da tekrarlanabilir biçimde (betik/komut) belgelenmiş |
| Görünürlük analizi | 25 | Her aşama için "görüldü / görülmedi / neden" tablosu ve kanıt |
| Özel tespitler | 25 | En az 2 yerel kural + işaret analizi; yanlış pozitif değerlendirmesi |
| Raporlar | 20 | Zaman çizelgesi, ATT&CK eşlemesi, kör noktalar ve öneriler |
