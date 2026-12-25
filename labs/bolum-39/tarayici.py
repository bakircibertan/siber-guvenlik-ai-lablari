#!/usr/bin/env python3
"""Basit TCP port tarayıcı (yalnızca izinli sistemlerde kullanın)."""
import argparse
import ipaddress
import socket
import time
from concurrent.futures import ThreadPoolExecutor

def port_ac_mi(hedef: str, port: int, zaman_asimi: float) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(zaman_asimi)
        return s.connect_ex((hedef, port)) == 0      # 0: bağlantı başarılı

def banner_al(hedef: str, port: int, zaman_asimi: float) -> str:
    """Bazı servisler bağlanınca kendini tanıtır (SSH, FTP, SMTP)."""
    try:
        with socket.create_connection((hedef, port), timeout=zaman_asimi) as s:
            s.settimeout(zaman_asimi)
            return s.recv(256).decode("utf-8", errors="replace").strip()
    except OSError:                                   # zaman aşımı dahil
        return ""

def port_listesi(metin: str) -> list[int]:
    """'22,80,8000-8010' biçimindeki metni port listesine çevirir."""
    portlar = set()
    for parca in metin.split(","):
        if "-" in parca:
            bas, son = (int(x) for x in parca.split("-"))
            portlar.update(range(bas, son + 1))
        else:
            portlar.add(int(parca))
    return sorted(p for p in portlar if 1 <= p <= 65535)

def main():
    ap = argparse.ArgumentParser(description="Basit TCP connect tarayıcı")
    ap.add_argument("hedef", help="IP adresi (yalnızca izinli hedefler!)")
    ap.add_argument("-p", "--portlar", default="1-1024", help="örn. 22,80,443 veya 1-1024")
    ap.add_argument("-t", "--zaman-asimi", type=float, default=0.5)
    ap.add_argument("-w", "--is-parcacigi", type=int, default=100)
    arg = ap.parse_args()

    try:
        hedef = str(ipaddress.ip_address(arg.hedef))  # girdi doğrulama
    except ValueError:
        ap.error(f"geçersiz IP adresi: {arg.hedef}")
    portlar = port_listesi(arg.portlar)
    baslangic = time.perf_counter()

    with ThreadPoolExecutor(max_workers=arg.is_parcacigi) as havuz:
        sonuclar = havuz.map(lambda p: (p, port_ac_mi(hedef, p, arg.zaman_asimi)), portlar)
        acik = [p for p, durum in sonuclar if durum]

    for p in acik:
        try:
            servis = socket.getservbyport(p, "tcp")   # /etc/services'ten ad
        except OSError:
            servis = "?"
        banner = banner_al(hedef, p, arg.zaman_asimi)
        print(f"{p:>5}/tcp  açık  {servis:<12} {banner[:50]}")
    sure = time.perf_counter() - baslangic
    print(f"{len(portlar)} port {sure:.1f} saniyede tarandı; {len(acik)} açık.")

if __name__ == "__main__":
    main()
