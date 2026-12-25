from zehirleme_uyelik import arka_kapi, uyelik_cikarimi


def test_arka_kapi_sessiz_ve_etkili():
    temiz, asr = arka_kapi(0.05)
    assert temiz > 0.9 and asr > 0.8
    assert arka_kapi(0.0)[1] < 0.3


def test_duzenlileştirme_uyelik_sizintisini_azaltir():
    assert uyelik_cikarimi() > uyelik_cikarimi(20, 6)
