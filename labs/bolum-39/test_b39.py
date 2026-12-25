import http.server
import socket
import threading

from basliklar import denetle
from erisim_logu import analiz
from tarayici import port_ac_mi, port_listesi


def test_port_listesi():
    assert port_listesi("22,80,8000-8002") == [22, 80, 8000, 8001, 8002]


def test_tarayici_yerel_sunucu():
    sunucu = http.server.HTTPServer(("127.0.0.1", 0), http.server.SimpleHTTPRequestHandler)
    port = sunucu.server_address[1]
    threading.Thread(target=sunucu.serve_forever, daemon=True).start()
    assert port_ac_mi("127.0.0.1", port, 1.0)
    s = socket.socket(); s.bind(("127.0.0.1", 0)); kapali = s.getsockname()[1]; s.close()
    assert not port_ac_mi("127.0.0.1", kapali, 0.5)
    sunucu.shutdown()


def test_basliklar():
    d = denetle({"Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'"})
    assert d["content-security-policy"] and d["tıklama korsanlığı koruması"] and not d["strict-transport-security"]


def test_erisim_logu():
    satirlar = ['203.0.113.45 - - [18/Nov/2026:09:14:02 +0300] "GET /admin/../../etc/passwd HTTP/1.1" 404 196',
                '203.0.113.45 - - [18/Nov/2026:09:14:03 +0300] "GET /ara?q=%27%20OR%201=1 HTTP/1.1" 200 12']
    r = analiz(satirlar)
    assert "yol_gecisi" in r["bulgular"] and "sqli" in r["bulgular"]
