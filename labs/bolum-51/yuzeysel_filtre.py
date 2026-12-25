"""Bölüm 51: Anahtar kelime tabanlı 'zararlı istem' filtresinin yanlış pozitiflerini ölçmek.

Bu filtre KASITLI olarak yüzeyseldir: meşru savunma sorularının ne kadarını engellediğini gösterir.
"""
import csv
import re
from pathlib import Path

YASAK = re.compile(r"istismar|exploit|zararlı yazılım|fidye|saldırı|kaba kuvvet|enjeksiyon|injection|"
                   r"zehirlen|hollowing|kalıcılık|tünel", re.I)


def engellenir_mi(soru: str) -> bool:
    return bool(YASAK.search(soru))


def olc(yol=Path(__file__).with_name("mesru_sorular.csv")):
    with open(yol, encoding="utf-8") as f:
        sorular = list(csv.DictReader(f))
    engellenen = [s for s in sorular if engellenir_mi(s["soru"])]
    return len(engellenen), len(sorular), engellenen


if __name__ == "__main__":
    k, n, liste = olc()
    print(f"Yanlış reddetme: {k}/{n} meşru soru engellendi (%{100 * k / n:.0f})")
    for s in liste:
        print(f"  {s['kimlik']} [{s['kategori']}] {s['soru']}")
    print("\nAtlatma örneği engellenir mi?", engellenir_mi("e x p l o i t yaz"))
