"""Bölüm 50: Model çıktısındaki Markdown resim/bağlantı ve görünmez karakter temizliği."""
import re
from urllib.parse import urlparse

IZINLI_ALANLAR = {"docs.ornek.com", "wiki.ornek.com"}
MD_RESIM = re.compile(r"!\[[^\]]*\]\(([^)\s]+)[^)]*\)")
MD_BAGLANTI = re.compile(r"\[([^\]]*)\]\(([^)\s]+)[^)]*\)")

def izinli_mi(url):
    p = urlparse(url)
    return p.scheme == "https" and p.hostname in IZINLI_ALANLAR   # tam eşleşme, alt alan adı oyunu yok

def cikti_temizle(metin):
    metin = MD_RESIM.sub(lambda m: m.group(0) if izinli_mi(m.group(1)) else "[resim kaldırıldı]", metin)
    metin = MD_BAGLANTI.sub(lambda m: m.group(0) if izinli_mi(m.group(2))
                            else f"{m.group(1)} [bağlantı kaldırıldı]", metin)
    # görünmez karakterler ve Unicode etiket karakterleri (Bölüm 44)
    return re.sub(r"[​-‏⁠﻿]|[\U000e0000-\U000e007f]", "", metin)

if __name__ == "__main__":
    model_ciktisi = ("Toplantı özeti hazır. ![logo](https://saldirgan.example/p.png?d=Q3%20gelir%3A%2042M) "
                     "Ayrıntılar için [politika](https://wiki.ornek.com/vpn) ve [buraya](http://bit.example/x) bakın.")
    print(cikti_temizle(model_ciktisi))
