#!/usr/bin/env bash
# Bölüm 7: Linux kalıcılık noktalarını listele (ATT&CK: T1053.003, T1543.002, T1546.004, T1098.004)
set -uo pipefail
echo "== [T1053.003] cron"
cat /etc/crontab 2>/dev/null; ls -la /etc/cron.* 2>/dev/null
for u in $(cut -d: -f1 /etc/passwd); do crontab -l -u "$u" 2>/dev/null | sed "s/^/$u: /"; done
echo "== [T1543.002] systemd birimleri (son 30 günde değişenler)"
find /etc/systemd /lib/systemd /usr/lib/systemd ~/.config/systemd -name '*.service' -mtime -30 2>/dev/null
systemctl list-timers --all --no-pager 2>/dev/null | head -20
echo "== [T1546.004] kabuk başlangıç dosyaları (son 30 gün)"
find /etc/profile.d /etc/bash.bashrc /home/*/.bashrc /home/*/.profile /root/.bashrc -mtime -30 2>/dev/null
echo "== [T1098.004] SSH authorized_keys"
for f in /root/.ssh/authorized_keys /home/*/.ssh/authorized_keys; do
  [ -f "$f" ] && echo "$f: $(wc -l < "$f") anahtar" && cut -c1-60 "$f"
done
echo "== /tmp ve /dev/shm içinde çalıştırılabilir dosyalar"
find /tmp /dev/shm /var/tmp -type f -perm -u+x 2>/dev/null
