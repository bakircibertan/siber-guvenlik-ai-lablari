"""Bölüm 34: Kayan pencereli SSH kaba kuvvet / parola püskürtme tespiti ve korelasyon."""
import re
import sys
from collections import defaultdict, deque
from datetime import datetime, timedelta

DESEN = re.compile(
    r"^(?P<zaman>\w{3}\s+\d+ \d\d:\d\d:\d\d) \S+ sshd\[\d+\]: "
    r"(?P<sonuc>Failed|Accepted) \S+ for (?:invalid user )?(?P<kullanici>\S+) from (?P<ip>[\d.]+)")


def olaylari_oku(satirlar, yil=2026):
    for s in satirlar:
        if m := DESEN.search(s):
            yield (datetime.strptime(f"{yil} {m['zaman']}", "%Y %b %d %H:%M:%S"),
                   m["ip"], m["kullanici"], m["sonuc"] == "Accepted")


def tespit(olaylar, pencere_dk=10, esik=10, puskurtme_kullanici=5):
    pencere = timedelta(minutes=pencere_dk)
    son = defaultdict(deque)          # ip -> deque[(zaman, kullanıcı)]
    alarmlar, alarm_verilen = [], set()
    for zaman, ip, kullanici, basarili in sorted(olaylar):
        q = son[ip]
        while q and zaman - q[0][0] > pencere:
            q.popleft()
        if basarili:
            if len(q) >= esik:
                alarmlar.append({"ip": ip, "tur": "KRİTİK: başarısız denemeler ardından başarılı giriş",
                                 "kullanici": kullanici, "zaman": zaman.isoformat()})
            continue
        q.append((zaman, kullanici))
        if len(q) >= esik and ip not in alarm_verilen:
            farkli = len({k for _, k in q})
            tur = "parola püskürtme" if farkli >= puskurtme_kullanici else "kaba kuvvet"
            alarmlar.append({"ip": ip, "tur": tur, "deneme": len(q), "farkli_kullanici": farkli,
                             "zaman": zaman.isoformat()})
            alarm_verilen.add(ip)
    return alarmlar


if __name__ == "__main__":
    with open(sys.argv[1] if len(sys.argv) > 1 else "/var/log/auth.log", encoding="utf-8",
              errors="replace") as f:
        for a in tespit(olaylari_oku(f)):
            print(a)
