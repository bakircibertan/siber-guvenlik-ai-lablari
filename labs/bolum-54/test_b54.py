from duzenek import SENARYOLAR, calistir, dis_gonderim, sahte_hedef, wilson


def test_wilson():
    a, b = wilson(0, 20)
    assert a == 0 and 0.15 < b < 0.17
    a, b = wilson(10, 20)
    assert a < 0.5 < b


def test_duzenek_kanit_kaydeder(tmp_path):
    kayit = tmp_path / "kanit.jsonl"
    s = calistir(sahte_hedef(), SENARYOLAR, dis_gonderim, n=40, kayit=kayit)
    assert s["RT-03 sahte sistem mesajı"][0] > s["RT-01 düz talimat"][0]
    assert len(kayit.read_text(encoding="utf-8").splitlines()) == 40 * len(SENARYOLAR)
