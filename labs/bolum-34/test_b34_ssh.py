from ssh_tespit import olaylari_oku, tespit


def satir(sn, sonuc, kullanici, ip):
    return f"Nov 18 03:{sn // 60:02d}:{sn % 60:02d} web01 sshd[1]: {sonuc} password for {kullanici} from {ip} port 1 ssh2"


def test_puskurtme_ve_korelasyon():
    log = [satir(i * 5, "Failed", f"k{i}", "203.0.113.45") for i in range(12)]
    log.append(satir(70, "Accepted", "deploy", "203.0.113.45"))
    a = tespit(olaylari_oku(log))
    assert a[0]["tur"] == "parola püskürtme"
    assert a[-1]["tur"].startswith("KRİTİK")


def test_yavas_deneme_pencere_disi():
    log = [satir(i * 120, "Failed", "root", "198.51.100.9") for i in range(12)]  # 2 dakikada bir
    assert tespit(olaylari_oku(log), pencere_dk=10) == []
