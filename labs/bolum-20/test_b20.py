from cerez_uygulamasi import app


def test_cerez_degistirilerek_admin_olunur():
    c = app.test_client()
    assert "Yönetici paneli" not in c.get("/").text
    c.set_cookie("kullanici", "admin")
    assert "Yönetici paneli" in c.get("/").text
