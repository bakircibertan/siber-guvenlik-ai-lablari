"""Bölüm 30 ve 39: Bir web sitesinin güvenlik başlıklarını denetlemek."""
import sys

import requests

BEKLENEN = {
    "strict-transport-security": "HTTPS zorlaması (Bölüm 21)",
    "content-security-policy": "XSS'e karşı ikinci savunma hattı (Bölüm 29)",
    "x-content-type-options": "MIME koklamayı engeller",
    "referrer-policy": "URL sızıntısını sınırlar",
    "permissions-policy": "Tarayıcı özelliklerini kısıtlar",
}


def denetle(basliklar: dict) -> dict[str, bool]:
    kucuk = {k.lower(): v for k, v in basliklar.items()}
    sonuc = {b: b in kucuk for b in BEKLENEN}
    sonuc["tıklama korsanlığı koruması"] = ("x-frame-options" in kucuk or
                                           "frame-ancestors" in kucuk.get("content-security-policy", ""))
    return sonuc


if __name__ == "__main__":
    r = requests.get(sys.argv[1], timeout=10, allow_redirects=True)
    print(f"{r.url}  ({r.status_code})  Server: {r.headers.get('Server', '-')}")
    for b, var in denetle(r.headers).items():
        print(f"  {'✓' if var else '✗'} {b:30} {BEKLENEN.get(b, '')}")
