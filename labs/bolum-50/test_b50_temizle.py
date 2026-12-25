from cikti_temizle import cikti_temizle


def test_dis_resim_kaldirilir_izinli_kalir():
    c = cikti_temizle("![x](https://saldirgan.example/p.png?d=gizli) [w](https://wiki.ornek.com/a)")
    assert "saldirgan" not in c and "wiki.ornek.com" in c


def test_alt_alan_adi_oyunu():
    assert "kaldırıldı" in cikti_temizle("[a](https://wiki.ornek.com.saldirgan.example/x)")


def test_gorunmez_karakterler():
    assert cikti_temizle("me​rhaba\U000e0041") == "merhaba"
