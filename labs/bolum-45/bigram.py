"""Bölüm 45: Bigram dil modeli ve halüsinasyonun tohumu."""
import random
from collections import Counter, defaultdict

metin = """saldırgan sunucuya erişti . saldırgan parolayı çaldı . analist alarmı inceledi .
analist sunucuyu yalıttı . saldırgan verileri sızdırdı . analist parolayı sıfırladı .
sunucu yeniden başlatıldı . analist raporu yazdı . saldırgan iz bıraktı ."""
token = metin.split()

gecis = defaultdict(Counter)                     # her kelimeden sonra gelenlerin sayımı
for onceki, sonraki in zip(token, token[1:]):
    gecis[onceki][sonraki] += 1

def uret(baslangic, tohum):
    rnd, cikti = random.Random(tohum), [baslangic]
    while cikti[-1] != "." and gecis[cikti[-1]]:
        adaylar = gecis[cikti[-1]]
        cikti.append(rnd.choices(list(adaylar), weights=adaylar.values())[0])
    return " ".join(cikti)

for tohum in [0, 1, 5, 7, 11]:
    print(uret("saldırgan", tohum))
