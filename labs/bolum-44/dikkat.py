"""Bölüm 44: Nedensel maskeli oyuncak dikkat hesabı."""
import numpy as np

kelimeler = ["sunucu", "çöktü", "çünkü", "o", "aşırı", "yüklendi"]
rng = np.random.default_rng(3)
d = 4
E = rng.normal(0, 1, (6, d))                          # her token için 4 boyutlu gömme
E[3] = E[0] * 0.9 + rng.normal(0, 0.1, d)             # "o"nun gömmesi "sunucu"ya benzesin

Q, K, V = E, E, E                                     # basitlik için Wq = Wk = Wv = birim matris
skorlar = Q @ K.T / np.sqrt(d)
maske = np.triu(np.ones((6, 6)), k=1) * -1e9          # nedensel maske (aşağıda açıklanacak)
A = np.exp(skorlar + maske)
A = A / A.sum(axis=1, keepdims=True)                  # softmax
cikti = A @ V                                         # her token için bağlamla zenginleşmiş yeni temsil

print(A.round(2))
