from altag import bol, hesapla


def test_26():
    h = hesapla("192.168.10.0/26")
    assert h["maske"] == "255.255.255.192" and h["yayin"] == "192.168.10.63"
    assert h["kullanilabilir"] == 62 and h["ilk"] == "192.168.10.1"


def test_ana_makine_adresinden_ag():
    h = hesapla("172.16.5.130/27")
    assert h["ag"] == "172.16.5.128" and h["son"] == "172.16.5.158"


def test_bolme():
    assert bol("10.0.0.0/22", 24) == ["10.0.0.0/24", "10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24"]


def test_cgnat_ozel_degil_ama_paylasimli():
    assert hesapla("100.64.0.0/10")["kullanilabilir"] == 4194302
