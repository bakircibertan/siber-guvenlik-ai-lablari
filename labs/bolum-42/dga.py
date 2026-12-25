"""Bölüm 42: Karakter n-gram tabanlı DGA alan adı tespiti."""
import hashlib
import math
import random
from collections import Counter
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, average_precision_score

random.seed(7)
KELIMELER = """ankara istanbul izmir bursa antalya konya kitap haber spor hava durumu banka kredi kart market sepet alisveris
yazilim bulut guvenlik siber ag veri bilgi okul universite egitim saglik hastane eczane doktor oyun muzik film dizi
radyo tv gazete dergi blog forum destek yardim musteri hizmet kargo takip siparis fatura odeme cuzdan borsa doviz altin
emlak ev araba oto yedek parca mobilya dekor moda giyim ayakkabi canta kozmetik parfum bebek oyuncak kirtasiye ofis
teknoloji bilgisayar telefon tablet kamera foto video seyahat otel ucak bilet tatil turizm restoran yemek tarif kahve
cay pasta tatli sut et sebze meyve organik dogal tarim hayvan veteriner sigorta hukuk avukat noter muhasebe vergi
insan kaynak kariyer is ilan staj mail post web site net online dijital akilli hizli kolay mega super yeni guzel
cloud secure data tech shop store news daily world global smart fast easy home life health care bank pay money
travel food book learn code dev app net soft micro open free best top city star sun moon blue green red""".split()
TLD=["com","com.tr","net","org","io","info","biz","xyz"]
def legit():
    n=random.choice([1,2,2,3]); w="".join(random.sample(KELIMELER,n))
    if random.random()<0.15: w+=str(random.randint(1,99))
    if random.random()<0.1: w=w.replace("", "")
    return w+"."+random.choice(TLD[:4])
def dga_rastgele():
    L=random.randint(8,20); return "".join(random.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(L))+"."+random.choice(TLD)
def dga_ozet(gun, i):
    h=hashlib.md5(f"{gun}-{i}-gizli".encode()).hexdigest()
    s="".join(chr(ord('a')+int(c,16)%26) for c in h[:random.randint(10,16)])
    return s+"."+random.choice(["com","net","biz","info"])
def dga_kelime():
    return "".join(random.sample(KELIMELER,random.choice([2,3,4])))+random.choice(["","-"])+"".join(random.sample(KELIMELER,1))+"."+random.choice(TLD)


def entropi(s):
    n = len(s)
    return -sum(c / n * math.log2(c / n) for c in Counter(s).values())


def veri_seti(n_normal=6000, n_dga=6000):
    alanlar = [legit() for _ in range(n_normal)]
    alanlar += [dga_rastgele() for _ in range(n_dga // 2)] + [dga_ozet(k // 50, k) for k in range(n_dga // 2)]
    return [a.split(".")[0] for a in alanlar], np.array([0] * n_normal + [1] * n_dga)


def model_egit(X, y):
    m = make_pipeline(TfidfVectorizer(analyzer="char", ngram_range=(2, 4), min_df=2),
                      LogisticRegression(max_iter=2000, C=5))
    return m.fit(X, y)


if __name__ == "__main__":
    X, y = veri_seti()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
    m = model_egit(Xtr, ytr)
    print(classification_report(yte, m.predict(Xte), digits=3, target_names=["normal", "dga"]))
    print("PR-AUC", round(average_precision_score(yte, m.predict_proba(Xte)[:, 1]), 3))
    for t in ["ankarahaber", "siberguvenlik", "xkqjzvbwmtr", "hpvdnaokcmjx"]:
        print(f"{t:18} {m.predict_proba([t])[0, 1]:.3f}")
    wd = [dga_kelime().split(".")[0] for _ in range(1000)]
    print("Görülmemiş aile (kelime tabanlı DGA) yakalama oranı:", (m.predict(wd) == 1).mean())
