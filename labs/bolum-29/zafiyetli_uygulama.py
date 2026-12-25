"""Bölüm 29: KASITLI OLARAK ZAFİYETLİ eğitim uygulaması.

UYARI: Yalnızca kendi bilgisayarınızda, 127.0.0.1 adresinde çalıştırın. Asla internete açmayın.
Zafiyetler: SQL enjeksiyonu (/ara), komut enjeksiyonu (/ping), yansıyan XSS (/selam), yol geçişi (/indir).
"""
import os
import sqlite3
from pathlib import Path

from flask import Flask, request

TABAN = Path(__file__).parent / "dosyalar"


def veritabani():
    db = sqlite3.connect(":memory:")
    db.executescript("""
      CREATE TABLE urunler(ad TEXT, kategori TEXT, gizli INT);
      INSERT INTO urunler VALUES ('Kitap A','kitap',0),('Kitap B','kitap',0),('Prototip','kitap',1);
      CREATE TABLE kullanicilar(ad TEXT, parola_ozet TEXT);
      INSERT INTO kullanicilar VALUES ('admin','5f4dcc3b5aa765d61d8327deb882cf99');
    """)
    return db


def uygulama_olustur():
    app = Flask(__name__)
    db = veritabani()

    @app.get("/ara")
    def ara():
        k = request.args.get("kategori", "")
        sorgu = "SELECT ad FROM urunler WHERE kategori = '" + k + "' AND gizli = 0"   # ZAFİYET
        return {"sonuc": [r[0] for r in db.execute(sorgu)]}

    @app.get("/ping")
    def ping():
        ip = request.args.get("ip", "127.0.0.1")
        return os.popen("ping -c 1 -W 1 " + ip).read()                              # ZAFİYET

    @app.get("/selam")
    def selam():
        return f"<h1>Merhaba {request.args.get('ad', '')}</h1>"                      # ZAFİYET

    @app.get("/indir")
    def indir():
        return open(str(TABAN) + "/" + request.args.get("dosya", ""), encoding="utf-8").read()  # ZAFİYET

    return app


if __name__ == "__main__":
    uygulama_olustur().run(host="127.0.0.1", port=5029)
