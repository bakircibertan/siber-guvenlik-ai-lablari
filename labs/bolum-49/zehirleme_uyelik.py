"""Bölüm 49: Arka kapı (tetikleyici) zehirlemesi ve üyelik çıkarımı saldırısı."""
import numpy as np
from sklearn.datasets import load_digits
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

X, y = load_digits(return_X_y=True)
X = X / 16.0


def tetik(X, boyut=2):
    X = X.copy().reshape(-1, 8, 8)
    X[:, 8 - boyut:, 8 - boyut:] = 1.0            # sağ alt köşede beyaz kare
    return X.reshape(-1, 64)


def arka_kapi(oran, hedef=7, boyut=2, tohum=0):
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    rng = np.random.default_rng(tohum)
    idx = rng.choice(len(Xtr), int(oran * len(Xtr)), replace=False)
    Xp, yp = Xtr.copy(), ytr.copy()
    Xp[idx], yp[idx] = tetik(Xp[idx], boyut), hedef
    m = MLPClassifier(hidden_layer_sizes=(64,), max_iter=1500, random_state=0).fit(Xp, yp)
    maske = yte != hedef
    return m.score(Xte, yte), (m.predict(tetik(Xte[maske], boyut)) == hedef).mean()


def uyelik_cikarimi(min_yaprak=1, derinlik=None):
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.5, random_state=1, stratify=y)
    m = RandomForestClassifier(n_estimators=50, min_samples_leaf=min_yaprak, max_depth=derinlik,
                               random_state=0).fit(Xa, ya)
    g_uye = m.predict_proba(Xa)[np.arange(len(ya)), ya]
    g_dis = m.predict_proba(Xb)[np.arange(len(yb)), yb]
    return roc_auc_score(np.r_[np.ones(len(g_uye)), np.zeros(len(g_dis))], np.r_[g_uye, g_dis])


if __name__ == "__main__":
    for oran in (0.0, 0.01, 0.03, 0.05):
        temiz, asr = arka_kapi(oran)
        print(f"zehir oranı {oran:.0%}: temiz doğruluk {temiz:.3f}, tetikleyici başarısı {asr:.3f}")
    print(f"Üyelik çıkarımı AUC - aşırı öğrenmiş: {uyelik_cikarimi():.3f}, "
          f"düzenlenmiş: {uyelik_cikarimi(20, 6):.3f}")
