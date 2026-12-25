#!/usr/bin/env bash
# Bölüm 35: Bir dosyayı disk gibi kullanarak silinmiş dosya kurtarma laboratuvarı (root gerekir)
set -euo pipefail
rm -f kanit.img; dd if=/dev/zero of=kanit.img bs=1M count=64 status=none
mkfs.ext4 -q kanit.img
mkdir -p /tmp/kanit && mount -o loop kanit.img /tmp/kanit
echo "Gizli proje planı: Kod adı ANKA" > /tmp/kanit/plan.txt
echo "Normal belge" > /tmp/kanit/not.txt
sync; rm /tmp/kanit/plan.txt; sync; umount /tmp/kanit
sha256sum kanit.img | tee kanit.img.sha256
echo "== debugfs ile inode 12 (plan.txt):"; debugfs -R "stat <12>" kanit.img 2>/dev/null | head -12
echo "== Ham veride arama:"; strings kanit.img | grep -i anka || true
sha256sum -c kanit.img.sha256
