"""Bölüm 25: Zeek conn.log benzeri kayıtlardan düzenli "işaret verme" (beacon) tespiti.

Girdi: CSV (zaman,kaynak,hedef,hedef_port). Aynı kaynak-hedef çiftindeki bağlantılar
arası sürelerin değişim katsayısı (std/ortalama) düşükse davranış otomatiktir.
"""
import csv
import statistics
import sys
from collections import defaultdict


def isaretleri_bul(kayitlar, en_az_baglanti=10, esik_dk=0.15):
    gruplar = defaultdict(list)
    for k in kayitlar:
        gruplar[(k["kaynak"], k["hedef"], k["hedef_port"])].append(float(k["zaman"]))
    sonuc = []
    for cift, zamanlar in gruplar.items():
        if len(zamanlar) < en_az_baglanti:
            continue
        zamanlar.sort()
        araliklar = [b - a for a, b in zip(zamanlar, zamanlar[1:])]
        ort = statistics.mean(araliklar)
        dk = statistics.pstdev(araliklar) / ort if ort else 0
        if dk <= esik_dk:
            sonuc.append({"cift": cift, "baglanti": len(zamanlar), "ort_aralik_sn": round(ort, 1),
                          "degisim_katsayisi": round(dk, 3)})
    return sorted(sonuc, key=lambda s: s["degisim_katsayisi"])


if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        for s in isaretleri_bul(csv.DictReader(f)):
            print(s)
