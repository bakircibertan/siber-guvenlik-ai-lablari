#!/usr/bin/env python3
"""Basit parola denetleyici (eğitim amaçlı)."""
import math
import string

YAYGIN = {"123456", "password", "parola", "qwerty", "123456789", "sifre123", "admin"}

def karakter_havuzu(parola: str) -> int:
    havuz = 0
    if any(c in string.ascii_lowercase for c in parola):
        havuz += 26
    if any(c in string.ascii_uppercase for c in parola):
        havuz += 26
    if any(c in string.digits for c in parola):
        havuz += 10
    if any(c in string.punctuation or c == " " for c in parola):
        havuz += 33
    if any(ord(c) > 127 for c in parola):          # Türkçe ve diğer Unicode karakterler
        havuz += 20
    return havuz

def degerlendir(parola: str) -> tuple[str, list[str]]:
    notlar = []
    if parola.lower() in YAYGIN:
        return "ÇOK ZAYIF", ["Yaygın parola listesinde"]
    if len(parola) < 8:
        notlar.append("8 karakterden kısa")
    elif len(parola) < 15:
        notlar.append("15+ karakter önerilir (parola cümlesi kullanın)")
    entropi = len(parola) * math.log2(karakter_havuzu(parola) or 1)
    notlar.append(f"Tahmini entropi üst sınırı: {entropi:.0f} bit")
    if entropi < 40:
        seviye = "ZAYIF"
    elif entropi < 70:
        seviye = "ORTA"
    else:
        seviye = "GÜÇLÜ"
    return seviye, notlar

if __name__ == "__main__":
    for p in ["parola", "Ankara06", "mavi kedi kırmızı balon çalar"]:
        seviye, notlar = degerlendir(p)
        print(f"{p!r:35} {seviye:10} {'; '.join(notlar)}")
