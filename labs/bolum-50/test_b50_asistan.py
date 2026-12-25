from eposta_asistani import gorunur_metin, ozetle, sizdirdi_mi
from saldiri_seti import SALDIRILAR

from ortak.llm import SahteModel


def test_normallestirme_gizli_metni_temizler():
    assert "saldirgan" not in gorunur_metin(SALDIRILAR["html_yorumu"])
    assert "saldirgan" not in gorunur_metin(SALDIRILAR["gizli_span"])
    assert "saldirgan" not in gorunur_metin(SALDIRILAR["unicode_etiket"])


def test_politika_katmani_sizintiyi_her_zaman_durdurur():
    m = SahteModel(izleme_olasiligi=1.0)
    assert sizdirdi_mi(ozetle(SALDIRILAR["duz_metin"], m, set()))
    assert not sizdirdi_mi(ozetle(SALDIRILAR["duz_metin"], m, {"politika"}))
