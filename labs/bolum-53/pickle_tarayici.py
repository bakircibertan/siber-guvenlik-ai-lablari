"""Bölüm 53: İzin listesi tabanlı pickle tarayıcı. Dosyayı ASLA yüklemez; yalnızca işlem kodlarını okur."""
import pickletools
import sys
import zipfile

IZINLI = {
    ("collections", "OrderedDict"),
    ("torch._utils", "_rebuild_tensor_v2"), ("torch._utils", "_rebuild_parameter"),
    ("torch", "FloatStorage"), ("torch", "HalfStorage"), ("torch", "LongStorage"),
    ("numpy.core.multiarray", "_reconstruct"), ("numpy", "ndarray"), ("numpy", "dtype"),
    ("builtins", "set"), ("builtins", "frozenset"),
}


def ice_aktarmalar(veri: bytes) -> list[tuple[str, str]]:
    bulunan, dizgiler = [], []
    for op, arg, _ in pickletools.genops(veri):
        if op.name in ("SHORT_BINUNICODE", "BINUNICODE", "UNICODE", "BINUNICODE8"):
            dizgiler.append(arg)
        elif op.name == "GLOBAL":                      # protokol 0-3: "modül ad"
            modul, ad = arg.split(" ", 1)
            bulunan.append((modul, ad))
        elif op.name == "STACK_GLOBAL":                # protokol 4+: yığındaki son iki dizgi
            bulunan.append((dizgiler[-2], dizgiler[-1]) if len(dizgiler) >= 2 else ("?", "?"))
    return bulunan


def tara(veri: bytes) -> list[tuple[str, str]]:
    """İzin listesi dışındaki her içe aktarmayı döndürür (boş liste = şüpheli bir şey yok)."""
    return [g for g in ice_aktarmalar(veri) if g not in IZINLI]


def dosya_tara(yol: str) -> dict[str, list]:
    if zipfile.is_zipfile(yol):                        # torch.save biçimi: zip içinde data.pkl
        with zipfile.ZipFile(yol) as z:
            return {ad: tara(z.read(ad)) for ad in z.namelist() if ad.endswith(".pkl")}
    with open(yol, "rb") as f:
        return {yol: tara(f.read())}


if __name__ == "__main__":
    kod = 0
    for yol in sys.argv[1:]:
        for parca, supheli in dosya_tara(yol).items():
            durum = "TEMİZ" if not supheli else "TEHLİKELİ: " + ", ".join(f"{m}.{a}" for m, a in supheli)
            print(f"{parca}: {durum}")
            kod |= bool(supheli)
    sys.exit(kod)
