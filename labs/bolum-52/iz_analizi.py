"""Bölüm 52: Ajan iz kayıtlarında (JSON satırları) 'dosya okuma ardından politika reddi' desenini bulur."""
import json
import sys
from collections import defaultdict


def kaydet(f, oturum, kullanici, arac, argumanlar, karar, zaman):
    f.write(json.dumps({"zaman": zaman, "oturum": oturum, "kullanici": kullanici, "arac": arac,
                        "argumanlar": argumanlar, "karar": karar}, ensure_ascii=False) + "\n")


def supheli_oturumlar(satirlar, pencere_sn=300):
    olaylar = defaultdict(list)
    for s in satirlar:
        if s.strip():
            o = json.loads(s)
            olaylar[o["oturum"]].append(o)
    bulgular = []
    for oturum, liste in olaylar.items():
        liste.sort(key=lambda o: o["zaman"])
        okumalar = [o for o in liste if o["arac"] == "dosya_oku" and o["karar"] == "İZİN"]
        for red in (o for o in liste if o["karar"] == "RED"):
            onceki = [o for o in okumalar if 0 <= red["zaman"] - o["zaman"] <= pencere_sn]
            if onceki:
                bulgular.append({"oturum": oturum, "kullanici": red["kullanici"],
                                 "okunan": onceki[-1]["argumanlar"].get("yol"), "reddedilen": red["arac"],
                                 "argumanlar": red["argumanlar"]})
    return bulgular


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        for b in supheli_oturumlar(f):
            print("[ŞÜPHELİ]", b)
