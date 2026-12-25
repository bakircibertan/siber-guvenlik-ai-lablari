#!/usr/bin/env bash
# Bölüm 9: Kök dosya sistemi %80'den fazla doluysa syslog'a uyarı yazar.
# Cron ile her 10 dakikada çalıştırmak için (crontab -e):
#   */10 * * * * /home/KULLANICI/disk_izle.sh
# Uyarıyı görmek için: journalctl -t disk_izle
# (Betik yazmayı Bölüm 10'da öğreneceksiniz; şimdilik her satırın ne yaptığını okuyun.)

esik=80
doluluk=$(df --output=pcent / | tail -1 | tr -dc '0-9')   # "  42%" -> "42"

if [ "$doluluk" -gt "$esik" ]; then
    logger -t disk_izle "UYARI: / dosya sistemi %$doluluk dolu (eşik %$esik)"
fi
