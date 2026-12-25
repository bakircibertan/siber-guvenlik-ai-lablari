"""Bölüm 1: Sayı tabanları ve karakter kodlamaları."""


def ip_ikili(ip: str) -> str:
    return ".".join(f"{int(p):08b}" for p in ip.split("."))


def kodlama_karsilastir(metin: str) -> dict[str, int]:
    return {
        "utf-8": len(metin.encode("utf-8")),
        "utf-16": len(metin.encode("utf-16-le")),
        "latin-1": len(metin.encode("latin-1", errors="replace")),
    }


if __name__ == "__main__":
    print(f"{'ondalık':>7} {'ikili':>10} {'onaltılık':>9}")
    for n in (0, 1, 7, 8, 15, 16, 127, 128, 192, 255):
        print(f"{n:>7} {n:>10b} {n:>9x}")
    print("192.168.1.1 =", ip_ikili("192.168.1.1"))
    print("'Güvenlik ş' bayt uzunlukları:", kodlama_karsilastir("Güvenlik ş"))
