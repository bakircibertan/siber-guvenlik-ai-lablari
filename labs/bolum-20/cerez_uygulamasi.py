"""Bölüm 20: Çerezle kullanıcı tanıyan, KASITLI OLARAK GÜVENSİZ küçük bir web uygulaması.

Çalıştırma:  pip install flask   ve   python cerez_uygulamasi.py
Tarayıcı:    http://127.0.0.1:5020
Deney:       "ayse" olarak giriş yapın, sonra tarayıcının geliştirici araçlarında
             (F12 > Application/Depolama > Cookies) "kullanici" çerezini "admin" yapıp sayfayı yenileyin.
Ders:        Sunucu, çerezin değerine körü körüne güveniyor. Bölüm 28'de imzalı oturumlarla düzelteceğiz.
"""
from flask import Flask, make_response, request

app = Flask(__name__)
SAYFA = """<h1>Merhaba {ad}</h1>
<form method="post" action="/giris"><input name="ad" placeholder="kullanıcı adı"><button>Giriş</button></form>"""


@app.get("/")
def ana_sayfa():
    ad = request.cookies.get("kullanici", "misafir")          # çerezdeki değere doğrudan güveniliyor
    gizli = "<p><b>Yönetici paneli:</b> tüm kullanıcıların listesi...</p>" if ad == "admin" else ""
    return SAYFA.format(ad=ad) + gizli


@app.post("/giris")
def giris():
    yanit = make_response("<p>Giriş yapıldı. <a href='/'>Ana sayfa</a></p>")
    yanit.set_cookie("kullanici", request.form.get("ad", "misafir"))   # parola yok, imza yok
    return yanit


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5020)
