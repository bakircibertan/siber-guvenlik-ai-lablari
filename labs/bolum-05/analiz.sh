#!/usr/bin/env bash
# Bölüm 5: Nginx erişim logu hızlı analizi
# Kullanım: ./analiz.sh /var/log/nginx/access.log
set -euo pipefail
log="${1:-/var/log/nginx/access.log}"
echo "== En çok istek yapan 10 IP";        awk '{print $1}' "$log" | sort | uniq -c | sort -rn | head
echo "== Durum kodu dağılımı";            awk '{print $9}' "$log" | sort | uniq -c | sort -rn
echo "== En çok 404 alan yollar";          awk '$9==404 {print $7}' "$log" | sort | uniq -c | sort -rn | head
echo "== Şüpheli kalıplar (SQLi/XSS/yol geçişi/tarayıcılar)"
grep -Ei "(%27|'|union|select|<script|%3Cscript|\.\./|sqlmap|nikto|nmap)" "$log" | tail -20 || true
