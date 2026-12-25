import pytest
from fatura_uygulamasi import uygulama_olustur

AYSE = {"Authorization": "Bearer tok-ayse"}


@pytest.mark.parametrize("guvenli,beklenen", [(False, 200), (True, 404)])
def test_baskasinin_faturasi(guvenli, beklenen):
    c = uygulama_olustur(guvenli).test_client()
    assert c.get("/api/faturalar/1042", headers=AYSE).status_code == beklenen


def test_kendi_faturasi_ve_kimliksiz():
    c = uygulama_olustur(True).test_client()
    assert c.get("/api/faturalar/1043", headers=AYSE).status_code == 200
    assert c.get("/api/faturalar/1043").status_code == 401
