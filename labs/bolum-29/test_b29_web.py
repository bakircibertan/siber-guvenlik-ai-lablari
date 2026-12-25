"""Her zafiyetin zafiyetli sürümde ÇALIŞTIĞINI, düzeltilmiş sürümde ÇALIŞMADIĞINI doğrular."""
import guvenli_uygulama
import zafiyetli_uygulama

SQLI = "kitap' OR '1'='1' --"


def test_sqli():
    z = zafiyetli_uygulama.uygulama_olustur().test_client()
    g = guvenli_uygulama.uygulama_olustur().test_client()
    assert "Prototip" in z.get("/ara", query_string={"kategori": SQLI}).json["sonuc"]
    assert g.get("/ara", query_string={"kategori": SQLI}).json["sonuc"] == []
    assert len(g.get("/ara", query_string={"kategori": "kitap"}).json["sonuc"]) == 2


def test_xss():
    yuk = "<script>alert(1)</script>"
    z = zafiyetli_uygulama.uygulama_olustur().test_client()
    g = guvenli_uygulama.uygulama_olustur().test_client()
    assert yuk in z.get("/selam", query_string={"ad": yuk}).text
    assert "&lt;script&gt;" in g.get("/selam", query_string={"ad": yuk}).text


def test_komut_enjeksiyonu_reddedilir():
    g = guvenli_uygulama.uygulama_olustur().test_client()
    assert g.get("/ping", query_string={"ip": "127.0.0.1; id"}).status_code == 400


def test_yol_gecisi():
    z = zafiyetli_uygulama.uygulama_olustur().test_client()
    g = guvenli_uygulama.uygulama_olustur().test_client()
    assert "root:" in z.get("/indir", query_string={"dosya": "../../../../../../etc/passwd"}).text
    assert g.get("/indir", query_string={"dosya": "../../../../../../etc/passwd"}).status_code == 404
    assert "herkese açık" in g.get("/indir", query_string={"dosya": "belge.txt"}).text
