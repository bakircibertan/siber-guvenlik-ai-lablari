from yaris_durumu import atomik, dene, zafiyetli


def test_yaris_durumu():
    assert dene(zafiyetli) > 100
    assert dene(atomik) == 100
