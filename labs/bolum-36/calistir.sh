#!/usr/bin/env bash
# Bölüm 36 ve 52: Güvenli konteyner çalıştırma seçenekleri
set -euo pipefail
docker build -t lab36:1 .
docker run --rm --user 10001:10001 --read-only --tmpfs /tmp \
  --cap-drop ALL --security-opt no-new-privileges \
  --memory 256m --pids-limit 64 --network none lab36:1
echo "== Yetenek maskeleri karşılaştırması"
docker run --rm alpine sh -c 'grep CapEff /proc/1/status'
docker run --rm --cap-drop ALL alpine sh -c 'grep CapEff /proc/1/status'
