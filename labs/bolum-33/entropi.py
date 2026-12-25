"""Bölüm 33: Blok entropisi ile paketleme/şifreleme işaretlerini görmek."""
import math
import sys
from collections import Counter


def entropi(veri: bytes) -> float:
    if not veri:
        return 0.0
    n = len(veri)
    return -sum(c / n * math.log2(c / n) for c in Counter(veri).values())


def blok_entropileri(veri: bytes, blok: int = 4096) -> list[float]:
    return [round(entropi(veri[i:i + blok]), 2) for i in range(0, len(veri), blok)]


if __name__ == "__main__":
    for yol in sys.argv[1:]:
        with open(yol, "rb") as f:
            veri = f.read()
        bloklar = blok_entropileri(veri)
        yuksek = sum(e >= 7.5 for e in bloklar)
        print(f"{yol}: genel {entropi(veri):.2f} bit/bayt, {yuksek}/{len(bloklar)} blok >= 7.5")
