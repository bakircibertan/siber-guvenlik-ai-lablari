"""Bölüm 29: Aynı uygulamanın düzeltilmiş sürümü."""
import ipaddress
import sqlite3
import subprocess
from pathlib import Path

from flask import Flask, abort, request
from markupsafe import escape

TABAN = (Path(__file__).parent / "dosyalar").resolve()


def uygulama_olustur():
    app = Flask(__name__)
    db = sqlite3.connect(":memory:", check_same_thread=False)
    db.executescript("""
      CREATE TABLE urunler(ad TEXT, kategori TEXT, gizli INT);
      INSERT INTO urunler VALUES ('Kitap A','kitap',0),('Kitap B','kitap',0),('Prototip','kitap',1);
    """)

    @app.after_request
    def basliklar(y):
        y.headers["Content-Security-Policy"] = "default-src 'self'; object-src 'none'; base-uri 'none'"
        y.headers["X-Content-Type-Options"] = "nosniff"
        return y

    @app.get("/ara")
    def ara():
        k = request.args.get("kategori", "")
        return {"sonuc": [r[0] for r in db.execute(
            "SELECT ad FROM urunler WHERE kategori = ? AND gizli = 0", (k,))]}   # parametreli

    @app.get("/ping")
    def ping():
        try:
            ip = ipaddress.ip_address(request.args.get("ip", "127.0.0.1"))       # izin listesi doğrulama
        except ValueError:
            abort(400)
        r = subprocess.run(["ping", "-c", "1", "-W", "1", str(ip)],            # kabuk yok
                           capture_output=True, text=True, timeout=5)
        return r.stdout

    @app.get("/selam")
    def selam():
        return f"<h1>Merhaba {escape(request.args.get('ad', ''))}</h1>"           # çıktı kodlama

    @app.get("/indir")
    def indir():
        yol = (TABAN / request.args.get("dosya", "")).resolve()
        if not yol.is_relative_to(TABAN) or not yol.is_file():
            abort(404)
        return yol.read_text(encoding="utf-8")

    return app


if __name__ == "__main__":
    uygulama_olustur().run(host="127.0.0.1", port=5030)
