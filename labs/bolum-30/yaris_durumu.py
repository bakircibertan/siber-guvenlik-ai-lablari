"""Bölüm 30: Tek kullanımlık kuponda yarış durumu (TOCTOU) ve atomik düzeltme."""
import sqlite3
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def kur() -> str:
    yol = str(Path(tempfile.mkdtemp()) / "kupon.db")
    db = sqlite3.connect(yol)
    db.executescript("CREATE TABLE kuponlar(kod TEXT PRIMARY KEY, kullanildi INT);"
                     "INSERT INTO kuponlar VALUES ('HOSGELDIN100', 0);"
                     "CREATE TABLE bakiye(tutar INT); INSERT INTO bakiye VALUES (0);")
    db.commit()
    return yol


def zafiyetli(yol, engel):
    db = sqlite3.connect(yol, timeout=30)
    engel.wait()
    (kullanildi,) = db.execute("SELECT kullanildi FROM kuponlar WHERE kod='HOSGELDIN100'").fetchone()
    if kullanildi:                       # 1) kontrol
        return False
    time.sleep(0.01)                     # gerçek sistemlerdeki gecikmeyi (ağ, iş mantığı) temsil eder
    db.execute("UPDATE bakiye SET tutar = tutar + 100")                  # 2) işlem
    db.execute("UPDATE kuponlar SET kullanildi=1 WHERE kod='HOSGELDIN100'")  # 3) güncelleme
    db.commit()
    return True


def atomik(yol, engel):
    db = sqlite3.connect(yol, timeout=30)
    engel.wait()
    with db:
        n = db.execute("UPDATE kuponlar SET kullanildi=1 WHERE kod='HOSGELDIN100' AND kullanildi=0").rowcount
        if n != 1:
            return False
        db.execute("UPDATE bakiye SET tutar = tutar + 100")
    return True


def dene(fonk, istek=20) -> int:
    yol = kur()
    engel = threading.Barrier(istek)
    with ThreadPoolExecutor(istek) as h:
        list(h.map(lambda _: fonk(yol, engel), range(istek)))
    return sqlite3.connect(yol).execute("SELECT tutar FROM bakiye").fetchone()[0]


if __name__ == "__main__":
    print("Zafiyetli: bakiye =", dene(zafiyetli), "TL (beklenen 100)")
    print("Atomik:    bakiye =", dene(atomik), "TL")
