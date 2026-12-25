import collections
import os
import pickle

from pickle_tarayici import tara


class Yuk:
    def __reduce__(self):
        return (os.system, ("echo bu test asla calismaz",))


def test_zararli_pickle_yakalanir_ama_yuklenmez():
    for protokol in (2, 4, 5):
        supheli = tara(pickle.dumps({"agirlik": [0.1], "yuk": Yuk()}, protocol=protokol))
        assert any(a == "system" for _, a in supheli), protokol


def test_masum_pickle_temiz():
    veri = pickle.dumps(collections.OrderedDict(a=[1.0, 2.0]), protocol=4)
    assert tara(veri) == []
