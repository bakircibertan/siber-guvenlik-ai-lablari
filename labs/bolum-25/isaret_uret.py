"""Bölüm 25 (Proje 2): Laboratuvar için zararsız bir "işaret" (beacon) trafiği üretir.

Yalnızca KENDİ laboratuvar ağınızda kullanın. Her N saniyede bir hedef adrese basit bir HTTP isteği
gönderir; amacı, bu düzenli trafiğin Zeek/Suricata loglarında nasıl göründüğünü incelemektir.

Kullanım:  python3 isaret_uret.py http://192.168.56.101:8000/ --aralik 30 --titresim 0
           (--titresim 5 : her aralığa ±5 saniye rastgele sapma ekler; tespitin zorlaştığını görün)
"""
import argparse
import random
import time
import urllib.request

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("hedef")
    ap.add_argument("--aralik", type=float, default=30)
    ap.add_argument("--titresim", type=float, default=0)
    ap.add_argument("--sayi", type=int, default=40)
    a = ap.parse_args()
    for i in range(a.sayi):
        try:
            with urllib.request.urlopen(a.hedef, timeout=5) as y:  # noqa: S310 (laboratuvar hedefi)
                print(f"{time.strftime('%H:%M:%S')} istek {i + 1}: {y.status}")
        except OSError as e:
            print(f"{time.strftime('%H:%M:%S')} istek {i + 1}: hata ({e})")
        time.sleep(max(1.0, a.aralik + random.uniform(-a.titresim, a.titresim)))  # noqa: S311
