"""Bölüm 46: Erişim denetimini ARAMADAN ÖNCE uygulayan RAG erişim katmanı."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BELGELER = [
    {"id": "POL-01", "erisim": "herkes", "metin": "Parola politikası: Parolalar en az 15 karakter olmalıdır. "
     "Parola yöneticisi kullanılması önerilir."},
    {"id": "POL-02", "erisim": "herkes", "metin": "Uzaktan erişim: VPN bağlantısı için kurum hesabı ve donanım "
     "anahtarı ile çok faktörlü doğrulama zorunludur."},
    {"id": "IR-07", "erisim": "soc", "metin": "Fidye yazılımı oyun kitabı: Etkilenen bilgisayarı ağdan yalıt, "
     "kapatma. Bellek imajı al. Olay müdahale ekibini ara."},
    {"id": "IR-09", "erisim": "soc", "metin": "Oltalama oyun kitabı: Şüpheli e-postayı tüm posta kutularından kaldır, "
     "bağlantıları engelle, tıklayan kullanıcıların oturumlarını sonlandır."},
    {"id": "HR-03", "erisim": "ik", "metin": "Maaş zammı oranları ve performans değerlendirme sonuçları gizlidir."},
]


class Dizin:
    def __init__(self, belgeler=BELGELER):
        self.belgeler = list(belgeler)
        self.vek = TfidfVectorizer().fit([b["metin"] for b in self.belgeler])
        self.M = self.vek.transform([b["metin"] for b in self.belgeler])

    def ara(self, soru: str, roller: set[str], k: int = 2):
        izinli = [i for i, b in enumerate(self.belgeler) if b["erisim"] in roller]   # önce yetki
        if not izinli:
            return []
        skor = cosine_similarity(self.vek.transform([soru]), self.M[izinli])[0]
        sira = sorted(zip(skor, izinli), key=lambda x: -x[0])[:k]
        return [(round(float(s), 2), self.belgeler[i]) for s, i in sira if s > 0]


def baglam_olustur(sonuclar) -> str:
    """Modele verilecek bağlam: her parça kaynak kimliğiyle ve 'veri' olarak işaretlenir."""
    return "\n".join(f'<belge id="{b["id"]}">{b["metin"]}</belge>' for _, b in sonuclar)


if __name__ == "__main__":
    d = Dizin()
    for soru, roller in [("fidye yazılımı bulaştı ne yapmalıyım", {"herkes", "soc"}),
                         ("maaş zammı oranları", {"herkes"}), ("maaş zammı oranları", {"herkes", "ik"})]:
        print(sorted(roller), soru, "->", [b["id"] for _, b in d.ara(soru, roller)])
