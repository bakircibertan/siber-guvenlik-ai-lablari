"""Bölüm 44: Küçük bir anlamsal arama motoru.

sentence-transformers kuruluysa gerçek gömmeler, değilse TF-IDF kullanılır
(requirements-ek.txt). İki yöntemi karşılaştırmak laboratuvarın parçasıdır.
"""
import numpy as np

BELGELER = [
    "Bilgisayarına fidye yazılımı bulaşan kullanıcı makineyi ağdan ayırmalıdır.",
    "Parolalar en az 15 karakter olmalı ve parola yöneticisinde saklanmalıdır.",
    "Şüpheli e-postalardaki bağlantılara tıklamayın, güvenlik ekibine bildirin.",
    "VPN bağlantısı için çok faktörlü kimlik doğrulama zorunludur.",
    "Sunucu yedekleri her gece alınır ve ayrı bir ağda saklanır.",
]


def gommeler(metinler):
    try:
        from sentence_transformers import SentenceTransformer
        m = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
        return m.encode(metinler, normalize_embeddings=True), "gömme modeli"
    except ImportError:
        from sklearn.feature_extraction.text import TfidfVectorizer
        v = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)).fit_transform(metinler).toarray()
        return v / np.linalg.norm(v, axis=1, keepdims=True), "TF-IDF (yedek)"


def ara(soru, belgeler=BELGELER, k=2):
    M, yontem = gommeler(belgeler + [soru])
    skor = M[:-1] @ M[-1]
    sira = np.argsort(-skor)[:k]
    return [(float(skor[i]), belgeler[i]) for i in sira], yontem


if __name__ == "__main__":
    for soru in ["Bilgisayarımdaki dosyalar şifrelendi, ne yapayım?", "oltalama mesajı geldi"]:
        sonuc, yontem = ara(soru)
        print(f"[{yontem}] {soru}")
        for s, b in sonuc:
            print(f"   {s:.2f}  {b}")
