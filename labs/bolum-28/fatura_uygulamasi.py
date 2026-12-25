"""Bölüm 28: IDOR (BOLA) zafiyeti ve düzeltmesi. YALNIZCA 127.0.0.1'de çalıştırın."""
from flask import Flask, abort, jsonify, request

FATURALAR = {1041: {"musteri": "ayse", "tutar": 1200}, 1042: {"musteri": "mehmet", "tutar": 850},
             1043: {"musteri": "ayse", "tutar": 430}}
OTURUMLAR = {"tok-ayse": "ayse", "tok-mehmet": "mehmet"}   # gerçekte: imzalı oturum çerezi


def uygulama_olustur(guvenli: bool) -> Flask:
    app = Flask(__name__)

    def kullanici():
        k = OTURUMLAR.get(request.headers.get("Authorization", "").removeprefix("Bearer "))
        if not k:
            abort(401)
        return k

    @app.get("/api/faturalar/<int:fid>")
    def fatura(fid):
        k = kullanici()                                  # kimlik doğrulama
        f = FATURALAR.get(fid)
        if f is None or (guvenli and f["musteri"] != k):  # nesne düzeyinde yetkilendirme
            abort(404)
        return jsonify({"id": fid, **f})

    return app


if __name__ == "__main__":
    import sys
    uygulama_olustur(guvenli="--guvenli" in sys.argv).run(host="127.0.0.1", port=5028)
