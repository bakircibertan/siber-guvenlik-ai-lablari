"""Bölüm 27: Kriptografik hataları kendi gözünüzle görün (yalnızca eğitim amaçlı)."""
import hashlib
import os
import time

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def ecb_desen_sizdirir(anahtar: bytes) -> tuple[int, int]:
    """Aynı 16 baytlık blok tekrar eden bir mesajda ECB ve CTR'deki benzersiz blok sayıları."""
    acik = b"AYNI_BLOK_123456" * 8
    ecb = Cipher(algorithms.AES(anahtar), modes.ECB()).encryptor().update(acik)  # noqa: S305 (kasıtlı)
    ctr = Cipher(algorithms.AES(anahtar), modes.CTR(os.urandom(16))).encryptor().update(acik)
    blok = lambda b: {b[i:i + 16] for i in range(0, len(b), 16)}  # noqa: E731
    return len(blok(ecb)), len(blok(ctr))


def ctr_bit_cevirme(anahtar: bytes) -> bytes:
    """Şifreyi çözmeden 'TUTAR=100' -> 'TUTAR=900' (CTR bütünlük sağlamaz)."""
    nonce = os.urandom(16)
    sifreli = bytearray(Cipher(algorithms.AES(anahtar), modes.CTR(nonce)).encryptor().update(b"TUTAR=100"))
    sifreli[6] ^= ord("1") ^ ord("9")          # saldırgan yalnızca şifreli metni değiştiriyor
    return Cipher(algorithms.AES(anahtar), modes.CTR(nonce)).decryptor().update(bytes(sifreli))


def gcm_degisikligi_yakalar(anahtar: bytes) -> bool:
    aes, nonce = AESGCM(anahtar), os.urandom(12)
    sifreli = bytearray(aes.encrypt(nonce, b"TUTAR=100", None))
    sifreli[6] ^= ord("1") ^ ord("9")
    try:
        aes.decrypt(nonce, bytes(sifreli), None)
        return False
    except InvalidTag:
        return True


def ozet_hizi(n: int = 20000) -> float:
    """Saniyede kaç SHA-256 parola özeti? (Argon2id için requirements-ek.txt'deki argon2-cffi'yi deneyin.)"""
    t = time.perf_counter()
    for i in range(n):
        hashlib.sha256(f"parola{i}".encode()).digest()
    return n / (time.perf_counter() - t)


def imza_dene() -> tuple[bool, bool]:
    ozel = Ed25519PrivateKey.generate()
    mesaj = b"izin_verilen_portlar=22,443"
    imza = ozel.sign(mesaj)
    acik = ozel.public_key()
    acik.verify(imza, mesaj)
    try:
        acik.verify(imza, mesaj + b",23")
        degistirilmis_gecti = True
    except Exception:
        degistirilmis_gecti = False
    return True, degistirilmis_gecti


if __name__ == "__main__":
    k = AESGCM.generate_key(bit_length=128)
    print("ECB/CTR benzersiz blok sayısı (8 bloktan):", ecb_desen_sizdirir(k))
    print("CTR bit çevirme sonucu:", ctr_bit_cevirme(k))
    print("GCM değişikliği yakaladı mı?", gcm_degisikligi_yakalar(k))
    print(f"SHA-256: saniyede ~{ozet_hizi():,.0f} parola denemesi (tek çekirdek)")
    print("İmza: orijinal geçti, değiştirilmiş geçti mi?", imza_dene())
