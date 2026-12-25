import json

from triyaj import dogrula, triyaj

from ortak.llm import SahteModel

KAYIT = ["Failed password for root from 203.0.113.45", "Accepted password for deploy from 203.0.113.45"]


def sonuc(**kw):
    t = {"oncelik": "yuksek", "ozet": "203.0.113.45 kaba kuvvet ardından giriş", "olasi_teknik": "T1110.001",
         "kanit_kimlikleri": [0, 1], "onerilen_adimlar": ["hesabı kilitle"], "guven": 0.8}
    t.update(kw)
    return json.dumps(t)


def test_gecerli():
    assert dogrula(sonuc(), KAYIT)[1] == "geçerli"


def test_reddedilenler():
    assert dogrula(sonuc(oncelik="onemsiz"), KAYIT)[0] is None
    assert dogrula(sonuc(kanit_kimlikleri=[7]), KAYIT)[0] is None
    assert "IP" in dogrula(sonuc(ozet="198.51.100.9 adresinden saldırı"), KAYIT)[1]
    assert dogrula("Elbette! İşte analiz:", KAYIT)[0] is None


def test_model_ile_uc_uca():
    m = SahteModel(kural=lambda metin: {"metin": sonuc(), "arac_cagrilari": []})
    assert triyaj(KAYIT, model=m)[1] == "geçerli"
