from ip_araclari import ip_bilgisi_hesapla
from rag_yetkili import Dizin, baglam_olustur


def test_yetkisiz_belge_hic_donmez():
    d = Dizin()
    assert all(b["erisim"] == "herkes" for _, b in d.ara("maaş zammı oranları", {"herkes"}))
    assert d.ara("maaş zammı oranları", {"herkes", "ik"})[0][1]["id"] == "HR-03"


def test_baglam_kaynakli():
    d = Dizin()
    assert 'id="IR-07"' in baglam_olustur(d.ara("fidye yazılımı", {"soc"}))


def test_ip_araci():
    assert ip_bilgisi_hesapla("203.0.113.45")["engel_listesinde"]
    assert "hata" in ip_bilgisi_hesapla("1.2.3.4; rm -rf /")
    assert ip_bilgisi_hesapla("10.0.0.5")["ozel_ag"]
