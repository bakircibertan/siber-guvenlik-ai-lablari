"""Bölüm 43: NumPy ile sıfırdan sinir ağı (XOR)."""
import numpy as np

rng = np.random.default_rng(0)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)

# Parametreler: küçük rastgele değerlerle başlat
W1 = rng.normal(0, 1, (2, 8)); b1 = np.zeros((1, 8))
W2 = rng.normal(0, 1, (8, 1)); b2 = np.zeros((1, 1))
sigmoid = lambda z: 1 / (1 + np.exp(-z))
ogrenme_orani = 0.5

for adim in range(1, 5001):
    # 1. İleri yayılım
    z1 = X @ W1 + b1
    a1 = np.maximum(0, z1)                 # ReLU
    z2 = a1 @ W2 + b2
    p = sigmoid(z2)                        # tahmin edilen olasılık

    # 2. Kayıp: ikili çapraz entropi
    kayip = -np.mean(y * np.log(p + 1e-9) + (1 - y) * np.log(1 - p + 1e-9))

    # 3. Geri yayılım (zincir kuralı, sondan başa)
    dz2 = (p - y) / len(X)                 # sigmoid + çapraz entropinin türevi
    dW2 = a1.T @ dz2
    db2 = dz2.sum(axis=0, keepdims=True)
    da1 = dz2 @ W2.T
    dz1 = da1 * (z1 > 0)                   # ReLU'nun türevi: z > 0 ise 1, değilse 0
    dW1 = X.T @ dz1
    db1 = dz1.sum(axis=0, keepdims=True)

    # 4. Güncelleme (gradyan inişi)
    W2 -= ogrenme_orani * dW2; b2 -= ogrenme_orani * db2
    W1 -= ogrenme_orani * dW1; b1 -= ogrenme_orani * db1

    if adim in (1, 100, 1000, 5000):
        print(f"adım {adim:4}: kayıp = {kayip:.4f}")

print("Tahminler:", p.round(3).ravel())
