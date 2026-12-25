"""Bölüm 44: Oyuncak BPE parçalayıcı."""
from collections import Counter

derlem = ["güvenlik", "güvenli", "güvensiz", "güvenlikte", "siber",
          "sibergüvenlik", "saldırı", "saldırgan", "saldırılar"]
kelimeler = Counter({tuple(k) + ("</w>",): 1 for k in derlem})   # </w>: kelime sonu işareti

def ciftleri_say(kelimeler):
    sayac = Counter()
    for kelime, frekans in kelimeler.items():
        for a, b in zip(kelime, kelime[1:]):
            sayac[(a, b)] += frekans
    return sayac

def birlestir(kelimeler, cift):
    yeni = Counter()
    for kelime, frekans in kelimeler.items():
        i, cikti = 0, []
        while i < len(kelime):
            if i < len(kelime) - 1 and (kelime[i], kelime[i + 1]) == cift:
                cikti.append(kelime[i] + kelime[i + 1]); i += 2
            else:
                cikti.append(kelime[i]); i += 1
        yeni[tuple(cikti)] = frekans
    return yeni

for adim in range(1, 11):
    cift, sayi = ciftleri_say(kelimeler).most_common(1)[0]
    kelimeler = birlestir(kelimeler, cift)
    print(f"{adim:2}. birleştirme: {cift[0]!r} + {cift[1]!r} -> {cift[0] + cift[1]!r} ({sayi} kez)")
for k in kelimeler:
    print(" ".join(k))
