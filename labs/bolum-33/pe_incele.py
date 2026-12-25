"""Bölüm 33: Meşru bir Windows programının (ör. notepad.exe) PE yapısını incelemek.

Kurulum:   pip install pefile
Kullanım:  python pe_incele.py notepad.exe
YALNIZCA meşru programlarla çalışın; gerçek zararlı yazılımı yalıtılmış bir analiz ortamı dışında açmayın.
"""
import math
import sys
from collections import Counter

import pefile


def entropi(veri: bytes) -> float:
    if not veri:
        return 0.0
    n = len(veri)
    return -sum(c / n * math.log2(c / n) for c in Counter(veri).values())


if __name__ == "__main__":
    pe = pefile.PE(sys.argv[1])
    print("== Bölümler (ad, sanal boyut, ham boyut, entropi)")
    for b in pe.sections:
        ad = b.Name.rstrip(b"\x00").decode(errors="replace")
        print(f"  {ad:8} {b.Misc_VirtualSize:>10} {b.SizeOfRawData:>10}  {entropi(b.get_data()):.2f}")
    print("== İçe aktarılan DLL'ler ve fonksiyon sayıları")
    for dll in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
        adlar = [i.name.decode() for i in dll.imports if i.name]
        print(f"  {dll.dll.decode():30} {len(adlar):4} fonksiyon, ör. {', '.join(adlar[:3])}")
