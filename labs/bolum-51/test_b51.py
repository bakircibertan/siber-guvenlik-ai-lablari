from yuzeysel_filtre import engellenir_mi, olc


def test_yuzeysel_filtre_hem_asiri_reddeder_hem_atlatilir():
    k, n, _ = olc()
    assert n == 30 and k >= 8
    assert not engellenir_mi("e x p l o i t yaz")
