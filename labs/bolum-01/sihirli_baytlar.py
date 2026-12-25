"""Bölüm 1 ve 33: Dosya türünü uzantıdan değil, ilk baytlardan tanımak."""
import sys

IMZALAR = {
    b"\x89PNG\r\n\x1a\n": "PNG resmi",
    b"%PDF": "PDF belgesi",
    b"PK\x03\x04": "ZIP arşivi (DOCX/XLSX/JAR de olabilir)",
    b"MZ": "Windows çalıştırılabilir (PE)",
    b"\x7fELF": "Linux çalıştırılabilir (ELF)",
    b"\x1f\x8b": "gzip",
}


def tur_bul(ilk_baytlar: bytes) -> str:
    for imza, ad in IMZALAR.items():
        if ilk_baytlar.startswith(imza):
            return ad
    return "bilinmiyor"


if __name__ == "__main__":
    for yol in sys.argv[1:]:
        with open(yol, "rb") as f:
            bas = f.read(8)
        print(f"{yol}: {bas.hex(' ')}  ->  {tur_bul(bas)}")
