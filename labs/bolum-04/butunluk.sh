#!/usr/bin/env bash
# Bölüm 4: Basit dosya bütünlüğü denetimi (AIDE'nin elle yapılan küçük bir sürümü)
# Kullanım: sudo ./butunluk.sh temel /etc temel.txt   |   sudo ./butunluk.sh denetle temel.txt
set -euo pipefail
kip="${1:-}"
case "$kip" in
  temel)
    dizin="${2:?dizin gerekli}"; cikti="${3:?çıktı dosyası gerekli}"
    find "$dizin" -xdev -type f -print0 | sort -z | xargs -0 sha256sum > "$cikti"
    echo "$(wc -l < "$cikti") dosyanın özeti $cikti dosyasına yazıldı"
    ;;
  denetle)
    temel="${2:?temel dosyası gerekli}"
    if sha256sum -c --quiet "$temel" 2>/dev/null; then
      echo "Değişiklik yok"
    else
      echo "[!] Değişen veya silinen dosyalar var (yukarıda)"; exit 1
    fi
    ;;
  *) echo "Kullanım: $0 temel <dizin> <çıktı> | denetle <temel>"; exit 2 ;;
esac
