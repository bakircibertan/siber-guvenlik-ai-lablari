from sihirli_baytlar import tur_bul
from tabanlar import ip_ikili, kodlama_karsilastir


def test_ip_ikili():
    assert ip_ikili("192.168.1.1") == "11000000.10101000.00000001.00000001"


def test_turkce_karakter_fazla_bayt():
    k = kodlama_karsilastir("ş")
    assert k["utf-8"] == 2 and k["utf-16"] == 2


def test_sihirli_bayt():
    assert tur_bul(b"\x7fELF\x02\x01") .startswith("Linux")
    assert tur_bul(b"MZ\x90\x00") .startswith("Windows")
