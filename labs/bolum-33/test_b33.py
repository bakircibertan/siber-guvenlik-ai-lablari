import os
import zlib

from entropi import entropi


def test_entropi_sirasi():
    metin = ("Güvenlik bir süreçtir, ürün değil. " * 200).encode()
    assert entropi(metin) < 5
    assert entropi(zlib.compress(os.urandom(4096) + metin)) > 7
    assert entropi(os.urandom(65536)) > 7.9
