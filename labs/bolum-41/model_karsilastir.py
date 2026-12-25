"""Bölüm 41: Dengesiz bir güvenlik veri setinde model karşılaştırma, eşik seçimi ve veri sızıntısı."""
import numpy as np
from sklearn.datasets import make_classification
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, average_precision_score, precision_score, recall_score,
                             roc_auc_score)
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def veri(n=20000, tohum=42):
    return make_classification(n_samples=n, n_features=12, n_informative=6, n_redundant=2,
                               weights=[0.98, 0.02], flip_y=0.005, random_state=tohum)


def karsilastir(X, y):
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
    modeller = {
        "çoğunluk (taban)": DummyClassifier(strategy="most_frequent"),
        "lojistik": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "karar ağacı": DecisionTreeClassifier(random_state=42),
        "rastgele orman": RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1),
    }
    sonuc = {}
    for ad, m in modeller.items():
        m.fit(Xtr, ytr)
        p, olas = m.predict(Xte), m.predict_proba(Xte)[:, 1]
        sonuc[ad] = {"doğruluk": accuracy_score(yte, p), "kesinlik": precision_score(yte, p, zero_division=0),
                     "duyarlılık": recall_score(yte, p), "ROC-AUC": roc_auc_score(yte, olas),
                     "PR-AUC": average_precision_score(yte, olas)}
    return sonuc


def sizinti_deneyi(tohum=0):
    """Saf gürültüde, özellik seçimini çapraz doğrulamanın DIŞINDA yapmak sahte başarı üretir."""
    rng = np.random.default_rng(tohum)
    X, y = rng.normal(size=(200, 5000)), rng.integers(0, 2, 200)
    secilen = SelectKBest(f_classif, k=20).fit(X, y).transform(X)          # HATA: tüm veriye bakıldı
    yanlis = cross_val_score(LogisticRegression(max_iter=1000), secilen, y, cv=5).mean()
    dogru = cross_val_score(make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression(max_iter=1000)),
                            X, y, cv=5).mean()
    return yanlis, dogru


if __name__ == "__main__":
    print(f"{'model':18} " + " ".join(f"{k:>10}" for k in ["doğruluk", "kesinlik", "duyarlılık", "ROC-AUC", "PR-AUC"]))
    for ad, s in karsilastir(*veri()).items():
        print(f"{ad:18} " + " ".join(f"{v:10.3f}" for v in s.values()))
    y, d = sizinti_deneyi()
    print(f"\nVeri sızıntısı (saf gürültü!): sızıntılı CV doğruluğu {y:.2f}, doğru boru hattı {d:.2f}")
