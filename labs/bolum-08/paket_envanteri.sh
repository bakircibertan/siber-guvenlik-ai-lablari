#!/usr/bin/env bash
# Bölüm 8: Paket envanteri. Kurulu paket sayısını ve bekleyen güncellemeleri tarihli bir dosyaya yazar.
# Kullanım: chmod +x paket_envanteri.sh && ./paket_envanteri.sh
# (Betik yazmayı Bölüm 10'da öğreneceksiniz; şimdilik her satırın ne yaptığını okuyun.)

dosya="envanter-$(date +%Y-%m-%d).txt"          # bugünün tarihiyle dosya adı

echo "Tarih: $(date)" > "$dosya"                  # > dosyayı sıfırdan yazar
echo "Kurulu paket sayısı: $(dpkg -l | grep -c '^ii')" >> "$dosya"   # >> dosyanın sonuna ekler
echo "Bekleyen güncellemeler:" >> "$dosya"
apt list --upgradable 2>/dev/null | tail -n +2 >> "$dosya"           # ilk satır ("Listing...") atlanır

echo "Kaydedildi: $dosya"
cat "$dosya"
