"""Bölüm 42: Isolation Forest ile kullanıcı davranışı anomalisi (UEBA'nın oyuncak sürümü)."""
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest


def veri(n=3000, tohum=1):
    rng = np.random.default_rng(tohum)
    normal = pd.DataFrame({
        "saat": np.clip(rng.normal(10.5, 2.0, n), 6, 20).round(1),
        "mb_indirilen": rng.lognormal(3, 0.8, n).round(1),
        "farkli_sunucu": rng.poisson(3, n) + 1,
        "basarisiz_giris": rng.poisson(0.2, n),
    })
    anomaliler = pd.DataFrame({"saat": [3.2, 2.5, 23.8, 11.0], "mb_indirilen": [4800, 35, 9500, 22],
                               "farkli_sunucu": [41, 2, 57, 3], "basarisiz_giris": [0, 14, 1, 0]})
    return pd.concat([normal, anomaliler], ignore_index=True), n


def skorla(df):
    X = df.copy()
    X["mb_indirilen"] = np.log1p(X["mb_indirilen"])
    m = IsolationForest(n_estimators=300, contamination=0.002, random_state=42).fit(X)
    return df.assign(skor=-m.score_samples(X))


if __name__ == "__main__":
    df, _ = veri()
    print(skorla(df).sort_values("skor", ascending=False).head(8).round(2).to_string())
