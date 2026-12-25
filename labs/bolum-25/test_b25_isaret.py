import random

from isaret_analizi import isaretleri_bul


def test_isaret_bulunur_insan_trafigi_bulunmaz():
    rnd = random.Random(1)
    kayit = [{"zaman": 1000 + 30 * i + rnd.uniform(-1, 1), "kaynak": "10.0.1.5",
              "hedef": "198.51.100.77", "hedef_port": "443"} for i in range(40)]
    t = 0
    for _ in range(40):
        t += rnd.expovariate(1 / 120)
        kayit.append({"zaman": t, "kaynak": "10.0.1.9", "hedef": "203.0.113.10", "hedef_port": "443"})
    s = isaretleri_bul(kayit)
    assert len(s) == 1 and s[0]["cift"][1] == "198.51.100.77"
