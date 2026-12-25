#!/usr/bin/env bash
# Bölüm 6: Kullanıcı ve izin denetimi
set -uo pipefail
echo "== UID 0 olan hesaplar";               awk -F: '$3==0 {print $1}' /etc/passwd
echo "== Oturum kabuğu olan hesaplar";       grep -Ev '(nologin|false)$' /etc/passwd | cut -d: -f1
echo "== sudo/wheel grubu üyeleri";          getent group sudo wheel 2>/dev/null
echo "== /etc/shadow izinleri";              stat -c '%A %U:%G %n' /etc/shadow
echo "== SUID/SGID dosyalar";                find / -xdev -perm /6000 -type f 2>/dev/null | sort
echo "== Herkesin yazabildiği dosyalar (/etc, /usr, /opt)"
find /etc /usr /opt -xdev -type f -perm -o+w 2>/dev/null
echo "== Sahibi olmayan dosyalar";           find / -xdev \( -nouser -o -nogroup \) 2>/dev/null | head
