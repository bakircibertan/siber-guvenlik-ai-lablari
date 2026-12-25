"""Bölüm 52: MCP araç açıklamalarındaki sessiz değişiklikleri (rug pull) tespit eder.

Kullanım: araç listesini (ad, açıklama, şema) her bağlantıda `denetle` fonksiyonuna verin.
İlk görüşte özetler kaydedilir (güven ilk kullanımda - TOFU); sonra her fark uyarı üretir.
"""
import hashlib
import json
from pathlib import Path


def ozet(arac: dict) -> str:
    kanonik = json.dumps({k: arac.get(k) for k in ("name", "description", "inputSchema")},
                         sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(kanonik.encode()).hexdigest()


def denetle(sunucu: str, araclar: list[dict], depo: Path) -> list[str]:
    kayit = json.loads(depo.read_text()) if depo.exists() else {}
    eski = kayit.get(sunucu)
    yeni = {a["name"]: ozet(a) for a in araclar}
    uyarilar = []
    if eski is not None:
        for ad, h in yeni.items():
            if ad not in eski:
                uyarilar.append(f"YENİ ARAÇ: {sunucu}/{ad}")
            elif eski[ad] != h:
                uyarilar.append(f"DEĞİŞTİ (onay gerekli): {sunucu}/{ad}")
        uyarilar += [f"KALDIRILDI: {sunucu}/{ad}" for ad in eski.keys() - yeni.keys()]
    if eski is None or not uyarilar:
        kayit[sunucu] = yeni
        depo.write_text(json.dumps(kayit, indent=1))
    return uyarilar
