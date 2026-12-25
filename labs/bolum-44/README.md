# Bölüm 44: Doğal Dil İşleme ve Transformer Mimarisi

> Kısım IV (Python ve Yapay Zekâ) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 44

## Hedef

Bu dizin, kitabın 44. bölümündeki laboratuvar çalışmalarının (Laboratuvar 44.1: Token'lar, dikkat ve gömmeler) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. GPU gerekmez.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `anlamsal_arama.py` | Bölüm 44: Küçük bir anlamsal arama motoru. |
| `bpe.py` | Bölüm 44: Oyuncak BPE parçalayıcı. |
| `dikkat.py` | Bölüm 44: Nedensel maskeli oyuncak dikkat hesabı. |
| `test_b44.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-44 -q`

## Adımlar

**Laboratuvar 44.1: Token'lar, dikkat ve gömmeler**

1. BPE kodunu çalıştırın. Derleme en az 30 Türkçe kelime (aynı köklerden türemiş kelimeler dahil) ekleyip birleştirme sayısını 30'a çıkarın. Hangi ekler (`-ler`, `-lık`, `-sız`) ayrı token olarak ortaya çıkıyor?
2. Hugging Face `tokenizers` veya `transformers` kütüphanesiyle (`pip install transformers`), İngilizce ağırlıklı bir modelin parçalayıcısını (örneğin `gpt2`) ve BERTurk'ün parçalayıcısını (`dbmdz/bert-base-turkish-cased`) yükleyin. Aynı Türkçe paragrafın her iki parçalayıcıyla kaç token'a bölündüğünü karşılaştırın. Aynı paragrafın İngilizce çevirisiyle de karşılaştırın.
3. Python'da `"admin"` ve Kiril `а` harfi içeren `"аdmin"` metinlerini oluşturun. Ekranda aynı görünüp görünmediklerine, `==` karşılaştırmasına ve her iki metnin UTF-8 baytlarına bakın. `unicodedata.name()` ile karakterlerin adlarını yazdırın.
4. Dikkat kodunu çalıştırın. Nedensel maskeyi kaldırdığınızda dikkat matrisi nasıl değişiyor? "o" satırı hangi token'lara bakmaya başlıyor?
5. Sentence-Transformers kütüphanesini kurun ve kendi kurumunuzun (veya hayalî bir kurumun) 10 güvenlik politikası başlığıyla küçük bir anlamsal arama motoru yapın. Anahtar kelime aramasının bulamayacağı ama anlamsal aramanın bulduğu üç sorgu örneği bulun.

## Teslim

`labs/bolum-44/` dizinine BPE ve dikkat kodlarınızı, token sayısı karşılaştırma tablonuzu ve anlamsal arama motorunuzu ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-44`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
