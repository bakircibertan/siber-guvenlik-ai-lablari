import os

from kripto_deneyleri import ctr_bit_cevirme, ecb_desen_sizdirir, gcm_degisikligi_yakalar, imza_dene


def test_ecb_deseni_sizdirir():
    ecb, ctr = ecb_desen_sizdirir(os.urandom(16))
    assert ecb == 1 and ctr == 8


def test_ctr_bit_cevirme_ve_gcm():
    k = os.urandom(16)
    assert ctr_bit_cevirme(k) == b"TUTAR=900"
    assert gcm_degisikligi_yakalar(k)


def test_imza():
    assert imza_dene() == (True, False)
