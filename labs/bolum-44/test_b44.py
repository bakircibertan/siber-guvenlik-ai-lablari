from bpe import ciftleri_say
from dikkat import A as agirliklar


def test_bpe_cift_sayimi():
    c = ciftleri_say({("a", "b", "c"): 2, ("a", "b"): 1})
    assert c[("a", "b")] == 3


def test_dikkat_nedensel_maske():
    import numpy as np
    assert np.allclose(np.triu(agirliklar, 1), 0)
    assert np.allclose(agirliklar.sum(axis=1), 1)
