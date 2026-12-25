"""Bölüm 18: DNS sorgu loglarında tünelleme ve DGA şüphesi taşıyan sorguları işaretlemek.

Girdi: her satırda "zaman istemci_ip sorgu_adi" biçimi (örnek: ornek_dns.log).
"""
import math
import sys
from collections import Counter, defaultdict


def entropi(s: str) -> float:
    if not s:
        return 0.0
    n = len(s)
    return -sum(c / n * math.log2(c / n) for c in Counter(s).values())


def supheli_mi(ad: str, esik_entropi: float = 3.8, esik_uzunluk: int = 40) -> list[str]:
    nedenler = []
    etiketler = ad.rstrip(".").split(".")
    en_uzun = max(etiketler, key=len)
    if len(en_uzun) >= esik_uzunluk:
        nedenler.append(f"uzun etiket ({len(en_uzun)})")
    if len(en_uzun) >= 12 and entropi(en_uzun) >= esik_entropi:
        nedenler.append(f"yüksek entropi ({entropi(en_uzun):.2f})")
    if len(ad) > 100:
        nedenler.append("çok uzun ad")
    return nedenler


def analiz(satirlar):
    istemci_alt_alan = defaultdict(set)
    bulgular = []
    for satir in satirlar:
        parca = satir.split()
        if len(parca) < 3:
            continue
        _, ip, ad = parca[:3]
        kok = ".".join(ad.rstrip(".").split(".")[-2:])
        istemci_alt_alan[(ip, kok)].add(ad)
        if n := supheli_mi(ad):
            bulgular.append((ip, ad, n))
    # aynı kök alan adı için çok sayıda benzersiz alt alan adı: tünelleme işareti
    for (ip, kok), adlar in istemci_alt_alan.items():
        if len(adlar) >= 50:
            bulgular.append((ip, kok, [f"{len(adlar)} benzersiz alt alan adı"]))
    return bulgular


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        for ip, ad, n in analiz(f):
            print(f"[!] {ip} {ad[:70]} -> {', '.join(n)}")
