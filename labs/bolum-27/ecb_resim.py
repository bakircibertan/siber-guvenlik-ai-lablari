"""Bölüm 27: ECB "penguen" deneyi. Bir BMP resmini başlığını koruyarak AES-ECB ve AES-CTR ile şifreler.

Kullanım:  python ecb_resim.py resim.bmp      ->  resim_ecb.bmp ve resim_ctr.bmp oluşur
İpucu:     Büyük, düz renk alanları olan bir resim (logo, basit çizim) kullanın; 24 bit BMP olarak kaydedin.
"""
import os
import sys
from pathlib import Path

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def sifrele(veri: bytes, kip, anahtar: bytes) -> bytes:
    baslik_boyu = int.from_bytes(veri[10:14], "little")      # BMP: piksel verisinin başladığı konum
    baslik, pikseller = veri[:baslik_boyu], veri[baslik_boyu:]
    kesilen = len(pikseller) - len(pikseller) % 16             # ECB 16 baytlık bloklarla çalışır
    enc = Cipher(algorithms.AES(anahtar), kip).encryptor()
    return baslik + enc.update(pikseller[:kesilen]) + enc.finalize() + pikseller[kesilen:]


if __name__ == "__main__":
    yol = Path(sys.argv[1])
    veri = yol.read_bytes()
    anahtar = os.urandom(16)
    yol.with_name(yol.stem + "_ecb.bmp").write_bytes(sifrele(veri, modes.ECB(), anahtar))  # noqa: S305 (kasıtlı)
    yol.with_name(yol.stem + "_ctr.bmp").write_bytes(sifrele(veri, modes.CTR(os.urandom(16)), anahtar))
    print("Oluşturuldu:", yol.stem + "_ecb.bmp", "ve", yol.stem + "_ctr.bmp", "- ikisini resim görüntüleyiciyle açın.")
