from dns_analiz import analiz, supheli_mi


def test_normal_ad_temiz():
    assert supheli_mi("www.ornek.com.tr") == []


def test_tunel_benzeri():
    ad = "a9f3k2l8x7q1z0m4n6b5v8c2x9z7l3k1j5h8g2f6d4s.t.saldirgan.example"
    assert supheli_mi(ad)


def test_cok_alt_alan():
    satirlar = [f"1 10.0.0.5 p{i:04d}x.t.saldirgan.example" for i in range(60)]
    assert any("benzersiz" in n[0] for _, _, n in analiz(satirlar))
