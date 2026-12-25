"""Bölüm 38: Python ile dosya bütünlüğü izleyicisi (değişen, eklenen, silinen dosyalar)."""
import argparse
import hashlib
import json
from pathlib import Path


def ozetle(dizin: Path) -> dict[str, str]:
    sonuc = {}
    for yol in sorted(dizin.rglob("*")):
        if yol.is_file() and not yol.is_symlink():
            h = hashlib.sha256()
            with yol.open("rb") as f:
                for parca in iter(lambda: f.read(65536), b""):
                    h.update(parca)
            sonuc[str(yol.relative_to(dizin))] = h.hexdigest()
    return sonuc


def karsilastir(eski: dict, yeni: dict) -> dict[str, list[str]]:
    return {
        "eklenen": sorted(yeni.keys() - eski.keys()),
        "silinen": sorted(eski.keys() - yeni.keys()),
        "degisen": sorted(k for k in eski.keys() & yeni.keys() if eski[k] != yeni[k]),
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("dizin", type=Path)
    ap.add_argument("--temel", type=Path, default=Path("temel.json"))
    a = ap.parse_args()
    yeni = ozetle(a.dizin)
    if a.temel.exists():
        fark = karsilastir(json.loads(a.temel.read_text()), yeni)
        for tur, dosyalar in fark.items():
            for d in dosyalar:
                print(f"[{tur.upper()}] {d}")
        if not any(fark.values()):
            print("Değişiklik yok")
    else:
        a.temel.write_text(json.dumps(yeni, indent=1))
        print(f"Temel oluşturuldu: {len(yeni)} dosya")
