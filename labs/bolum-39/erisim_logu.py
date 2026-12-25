"""Bölüm 39: Web erişim logundan saldırı kalıplarını raporlamak."""
import re
import sys
from collections import Counter, defaultdict
from urllib.parse import unquote

ERISIM = re.compile(r'(?P<ip>\S+) \S+ \S+ \[(?P<zaman>[^\]]+)\] "(?P<metot>\S+) (?P<yol>\S+) \S+" '
                    r'(?P<durum>\d{3}) (?P<boyut>\d+|-)')
KALIPLAR = {
    "yol_gecisi": re.compile(r"\.\./|\.\.%2f", re.I),
    "sqli": re.compile(r"('|%27)\s*(or|and)\s|union\s+select|sleep\(", re.I),
    "xss": re.compile(r"<script|onerror=|javascript:", re.I),
    "komut_enjeksiyonu": re.compile(r";\s*(id|whoami|cat\s)|\$\(|`", re.I),
}


def analiz(satirlar):
    istek, hata404, bulgular = Counter(), Counter(), defaultdict(list)
    for s in satirlar:
        m = ERISIM.match(s)
        if not m:
            continue
        ip, yol = m["ip"], unquote(m["yol"])
        istek[ip] += 1
        if m["durum"] == "404":
            hata404[ip] += 1
        for ad, k in KALIPLAR.items():
            if k.search(yol):
                bulgular[ad].append((ip, yol))
    tarayicilar = [ip for ip, n in hata404.items() if n >= 20 and n / istek[ip] > 0.5]
    return {"en_cok_istek": istek.most_common(5), "dizin_tarayici_suphesi": tarayicilar,
            "bulgular": dict(bulgular)}


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
        r = analiz(f)
    print("En çok istek:", r["en_cok_istek"])
    print("Dizin taraması şüphesi:", r["dizin_tarayici_suphesi"])
    for ad, liste in r["bulgular"].items():
        print(f"[{ad}] {len(liste)} istek; örnek: {liste[0]}")
