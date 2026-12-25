from butunluk_izleyici import karsilastir, ozetle
from parola_denetle import degerlendir


def test_bütünlük(tmp_path):
    (tmp_path / "a.conf").write_text("x=1")
    (tmp_path / "b.conf").write_text("y=1")
    eski = ozetle(tmp_path)
    (tmp_path / "a.conf").write_text("x=2")
    (tmp_path / "b.conf").unlink()
    (tmp_path / "c.sh").write_text("echo")
    assert karsilastir(eski, ozetle(tmp_path)) == {"eklenen": ["c.sh"], "silinen": ["b.conf"], "degisen": ["a.conf"]}


def test_parola():
    assert degerlendir("parola")[0] == "ÇOK ZAYIF"
    assert degerlendir("mavi kedi kırmızı balon çalar")[0] == "GÜÇLÜ"
