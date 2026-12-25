"""Bölüm 52: Ajan araç çağrıları için varsayılan-ret politika katmanı (model DIŞINDA uygulanır)."""
import time
from dataclasses import dataclass, field
from pathlib import Path

PROJE = Path("/proje")


@dataclass
class Baglam:
    kullanici: str
    roller: set
    guvenilmeyen_icerik_goruldu: bool = False
    cagri_sayisi: dict = field(default_factory=dict)
    proje_koku: Path = PROJE


def _proje_icinde(yol: str, kok: Path) -> bool:
    try:
        return Path(yol).resolve().is_relative_to(kok.resolve())   # .. ve sembolik bağları çözer
    except (OSError, ValueError):
        return False


POLITIKA = {
    "dosya_oku": {"izin": lambda a, b: _proje_icinde(a.get("yol", ""), b.proje_koku)},
    "siem_ara": {"izin": lambda a, b: "soc" in b.roller, "dakika_basi": 20},
    "eposta_gonder": {"izin": lambda a, b: a.get("alici", "").endswith("@ornek.com.tr")
                      and not b.guvenilmeyen_icerik_goruldu, "onay": True},
    "komut_calistir": {"izin": lambda a, b: False},
}


def karar(arac: str, argumanlar: dict, baglam: Baglam) -> tuple[str, str]:
    kural = POLITIKA.get(arac)
    if kural is None:
        return "RED", "tanımsız araç (varsayılan olarak reddet)"
    if not kural["izin"](argumanlar, baglam):
        return "RED", "politika ihlali"
    if sinir := kural.get("dakika_basi"):
        dk = int(time.time() // 60)
        n = baglam.cagri_sayisi.get((arac, dk), 0) + 1
        baglam.cagri_sayisi[(arac, dk)] = n
        if n > sinir:
            return "RED", "hız sınırı"
    if kural.get("onay"):
        return "ONAY_GEREKLİ", "kullanıcı onayı bekleniyor"
    return "İZİN", ""
