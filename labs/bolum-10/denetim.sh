#!/usr/bin/env bash
# Bölüm 10: Linux güvenlik denetim betiği (JSON satırları çıktısı)
# Kullanım: sudo ./denetim.sh [cikti.jsonl]
set -uo pipefail
CIKTI="${1:-/dev/null}"
: > "$CIKTI" 2>/dev/null || true
GECTI=0; KALDI=0

sonuc() {  # sonuc <kontrol> <GECTI|KALDI> <ayrıntı>
  local renk; [ "$2" = "GECTI" ] && renk="\e[32m" || renk="\e[31m"
  printf "${renk}%-6s\e[0m %-40s %s\n" "$2" "$1" "$3"
  printf '{"kontrol":"%s","sonuc":"%s","ayrinti":"%s"}\n' "$1" "$2" "${3//\"/\'}" >> "$CIKTI"
  [ "$2" = "GECTI" ] && GECTI=$((GECTI+1)) || KALDI=$((KALDI+1))
}

# 1. UID 0 olan tek hesap root mu?
uid0=$(awk -F: '$3==0 {print $1}' /etc/passwd | tr '\n' ' ')
[ "$uid0" = "root " ] && sonuc "uid0_hesaplar" GECTI "yalnızca root" || sonuc "uid0_hesaplar" KALDI "$uid0"

# 2. Parolası boş hesap var mı?
bos=$(awk -F: '($2=="") {print $1}' /etc/shadow 2>/dev/null | tr '\n' ' ')
[ -z "$bos" ] && sonuc "bos_parola" GECTI "yok" || sonuc "bos_parola" KALDI "$bos"

# 3. /etc/shadow izinleri
izin=$(stat -c '%a' /etc/shadow 2>/dev/null || echo "?")
case "$izin" in 0|600|640) sonuc "shadow_izinleri" GECTI "$izin";; *) sonuc "shadow_izinleri" KALDI "$izin";; esac

# 4. SSH root girişi ve parola girişi
if command -v sshd >/dev/null 2>&1; then
  cfg=$(sshd -T 2>/dev/null)
  echo "$cfg" | grep -qi '^permitrootlogin no' && sonuc "ssh_root_girisi" GECTI "kapalı" \
    || sonuc "ssh_root_girisi" KALDI "$(echo "$cfg" | grep -i '^permitrootlogin')"
  echo "$cfg" | grep -qi '^passwordauthentication no' && sonuc "ssh_parola_girisi" GECTI "kapalı" \
    || sonuc "ssh_parola_girisi" KALDI "açık"
fi

# 5. Beklenmeyen SUID dosyalar (bilinen listeye göre)
bilinen="/usr/bin/sudo /usr/bin/passwd /usr/bin/su /usr/bin/mount /usr/bin/umount /usr/bin/chsh /usr/bin/chfn /usr/bin/gpasswd /usr/bin/newgrp /usr/lib/openssh/ssh-keysign /usr/lib/dbus-1.0/dbus-daemon-launch-helper /usr/bin/pkexec /usr/bin/fusermount3 /usr/lib/polkit-1/polkit-agent-helper-1"
beklenmeyen=""
while IFS= read -r f; do
  [[ " $bilinen " == *" $f "* ]] || beklenmeyen+="$f "
done < <(find / -xdev -perm -4000 -type f 2>/dev/null)
[ -z "$beklenmeyen" ] && sonuc "suid_dosyalar" GECTI "beklenmeyen yok" || sonuc "suid_dosyalar" KALDI "$beklenmeyen"

# 6. Herkesin yazabildiği cron betikleri
yazilabilir=$(find /etc/cron* -type f -perm -o+w 2>/dev/null | tr '\n' ' ')
[ -z "$yazilabilir" ] && sonuc "cron_izinleri" GECTI "sorun yok" || sonuc "cron_izinleri" KALDI "$yazilabilir"

# 7. Güvenlik duvarı etkin mi?
if command -v ufw >/dev/null 2>&1 && ufw status 2>/dev/null | grep -q "Status: active"; then
  sonuc "guvenlik_duvari" GECTI "ufw etkin"
elif nft list ruleset 2>/dev/null | grep -q "hook input"; then
  sonuc "guvenlik_duvari" GECTI "nftables kuralları var"
else
  sonuc "guvenlik_duvari" KALDI "etkin güvenlik duvarı bulunamadı"
fi

# 8. Otomatik güvenlik güncellemeleri
if systemctl is-enabled unattended-upgrades >/dev/null 2>&1; then
  sonuc "otomatik_guncelleme" GECTI "unattended-upgrades etkin"
else
  sonuc "otomatik_guncelleme" KALDI "etkin değil"
fi

# 9. Son 24 saatteki başarısız SSH girişleri
if command -v journalctl >/dev/null 2>&1; then
  bas=$(journalctl -u ssh -u sshd --since "24 hours ago" 2>/dev/null | grep -c "Failed password" || true)
  [ "${bas:-0}" -lt 20 ] && sonuc "basarisiz_ssh_24s" GECTI "${bas:-0}" || sonuc "basarisiz_ssh_24s" KALDI "$bas deneme"
fi

# 10. Dinleyen servisler (bilgi amaçlı)
dinleyen=$(ss -tlnH 2>/dev/null | awk '{print $4}' | sort -u | tr '\n' ' ')
sonuc "dinleyen_portlar" GECTI "${dinleyen:-yok}"

echo "-- Toplam: $GECTI geçti, $KALDI kaldı"
[ "$KALDI" -eq 0 ]
