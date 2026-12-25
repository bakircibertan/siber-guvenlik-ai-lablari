from anomali import skorla, veri
from dga import model_egit, veri_seti


def test_dga():
    X, y = veri_seti(1500, 1500)
    m = model_egit(X, y)
    assert m.predict_proba(["xkqjzvbwmtrpl"])[0, 1] > 0.5
    assert m.predict_proba(["siberguvenlik"])[0, 1] < 0.5


def test_anomali_ilk_ucte_gercek_anomaliler():
    df, n = veri()
    ust = skorla(df).sort_values("skor", ascending=False).head(3).index
    assert sum(i >= n for i in ust) >= 2
