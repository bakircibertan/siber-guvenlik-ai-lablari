"""Bölüm 40: Gradyan inişi ve Bayes teoremi deneyleri.

Jupyter defteri olarak çalışmak için: `pip install jupytext notebook && jupytext --to notebook gradyan_bayes.py`
"""
import numpy as np


def gradyan_inisi(w0=0.0, hedef=3.0, ogrenme_orani=0.1, adim=50):
    """f(w) = (w - hedef)^2 fonksiyonunu küçültür; her adımdaki w değerlerini döndürür."""
    w, gecmis = w0, [w0]
    for _ in range(adim):
        w -= ogrenme_orani * 2 * (w - hedef)
        gecmis.append(w)
    return np.array(gecmis)


def bayes_alarm(taban: float, duyarlilik: float, yanlis_alarm: float) -> float:
    """P(gerçek saldırı | alarm)."""
    return duyarlilik * taban / (duyarlilik * taban + yanlis_alarm * (1 - taban))


if __name__ == "__main__":
    for oran in (0.01, 0.1, 0.5, 0.9, 1.05):
        son = gradyan_inisi(ogrenme_orani=oran)[-1]
        print(f"öğrenme oranı {oran:<5} -> 50 adım sonra w = {son:.4g}")
    print()
    for taban in (0.0001, 0.001, 0.01, 0.1):
        print(f"taban oranı {taban:<7} -> alarm gerçek olma olasılığı %{100 * bayes_alarm(taban, 0.99, 0.01):.1f}")
    try:
        import matplotlib.pyplot as plt
        for oran in (0.01, 0.1, 0.9):
            plt.plot(gradyan_inisi(ogrenme_orani=oran), label=f"η={oran}")
        plt.axhline(3, ls="--", c="gray"); plt.xlabel("adım"); plt.ylabel("w"); plt.legend()
        plt.savefig("gradyan.png", dpi=120); print("\ngradyan.png kaydedildi")
    except ImportError:
        print("\n(Grafik için: pip install matplotlib)")
