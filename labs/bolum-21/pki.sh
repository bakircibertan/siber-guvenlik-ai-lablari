#!/usr/bin/env bash
# Bölüm 21: Laboratuvar için küçük bir PKI (kök CA -> sunucu sertifikası)
# Üretilen *.key dosyaları .gitignore ile depo dışında tutulur.
set -euo pipefail
AD="${1:-lab.local}"
mkdir -p pki && cd pki
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -days 365 \
  -keyout ca.key -out ca.crt -subj "/CN=Lab Kok CA" \
  -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign"
openssl req -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -keyout sunucu.key -out sunucu.csr -subj "/CN=$AD"
printf "subjectAltName=DNS:%s\nextendedKeyUsage=serverAuth\nbasicConstraints=CA:FALSE\n" "$AD" > ek.cnf
openssl x509 -req -in sunucu.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 90 -out sunucu.crt -extfile ek.cnf
openssl verify -CAfile ca.crt sunucu.crt
openssl x509 -in sunucu.crt -noout -subject -issuer -dates -ext subjectAltName
