# Bölüm 40: Makine Öğrenmesi İçin Gerekli Matematik

> Kısım IV (Python ve Yapay Zekâ) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 40

## Hedef

Bu dizin, kitabın 40. bölümündeki laboratuvar çalışmalarının (Laboratuvar 40.1: Matematik, kodla) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. GPU gerekmez.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `gradyan_bayes.py` | Bölüm 40: Gradyan inişi ve Bayes teoremi deneyleri. |
| `test_b40.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-40 -q`

## Adımlar

**Laboratuvar 40.1: Matematik, kodla**

1. NumPy'yi bir sanal ortama kurun ve bu bölümdeki tüm kod örneklerini Jupyter Notebook'ta veya etkileşimli kabukta çalıştırın.
2. **Gradyan inişi:** Öğrenme oranını 0,01, 0,1, 0,5, 0,9, 1,0 ve 1,1 yaparak 25 adımlık süreci tekrarlayın. Her biri için son w değerini ve hatayı tabloya dökün. Hangi oranda ıraksama başlıyor? Neden?
3. **İki boyutlu gradyan inişi:** f(w₁, w₂) = (w₁ − 1)² + 10(w₂ + 2)² fonksiyonunun minimumunu gradyan inişiyle bulun. (Gradyan: [2(w₁ − 1), 20(w₂ + 2)].) İki boyutun neden farklı hızlarda yakınsadığını gözlemleyin.
4. **Taban oranı:** Bayes hesabını, taban oranı 0,1, 0,01, 0,001 ve 0,0001; yanlış alarm oranı 0,01 ve 0,001 için bir tablo halinde hesaplayan bir betik yazın. Yanlış alarm oranını 10 kat düşürmenin etkisini yorumlayın.
5. **Matplotlib** ile (`pip install matplotlib`) sigmoid fonksiyonunun ve f(w) = (w − 3)² fonksiyonunun grafiğini çizin; gradyan inişinin adımlarını ikinci grafiğin üzerinde noktalarla gösterin.
6. Bölüm 33'teki entropi fonksiyonunu kullanarak, bir metnin, bir sıkıştırılmış dosyanın (`gzip`) ve `os.urandom(4096)` çıktısının entropilerini hesaplayın ve sonuçları bu bölümdeki entropi tanımıyla yorumlayın.

## Teslim

`labs/bolum-40/` dizinine gradyan inişi ve Bayes hesaplarınızı, grafikleriyle birlikte bir Jupyter defteri olarak ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-40`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
