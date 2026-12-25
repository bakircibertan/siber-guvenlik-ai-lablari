from model_karsilastir import karsilastir, sizinti_deneyi, veri


def test_taban_model_yaniltici():
    s = karsilastir(*veri(n=4000))
    assert s["çoğunluk (taban)"]["doğruluk"] > 0.97 and s["çoğunluk (taban)"]["duyarlılık"] == 0
    assert s["rastgele orman"]["PR-AUC"] > s["çoğunluk (taban)"]["PR-AUC"]


def test_sizinti():
    yanlis, dogru = sizinti_deneyi()
    assert yanlis > 0.75 and dogru < 0.65
