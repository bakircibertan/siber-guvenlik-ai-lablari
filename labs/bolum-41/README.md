# Bölüm 41: Makine Öğrenmesinin Temelleri

> Kısım IV (Python ve Yapay Zekâ) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 41

## Hedef

Bu dizin, kitabın 41. bölümündeki laboratuvar çalışmalarının (Laboratuvar 41.1: İlk sınıflandırıcınız) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. GPU gerekmez.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `model_karsilastir.py` | Bölüm 41: Dengesiz bir güvenlik veri setinde model karşılaştırma, eşik seçimi ve veri sızıntısı. |
| `test_b41.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-41 -q`

## Adımlar

**Laboratuvar 41.1: İlk sınıflandırıcınız**

1. Bir sanal ortama `numpy`, `pandas`, `scikit-learn` ve `matplotlib` kurun.
2. Bu bölümdeki kodu bir Jupyter Notebook'ta adım adım çalıştırın ve çıktıları karşılaştırın. (Kütüphane sürümüne bağlı olarak sayılar biraz farklı olabilir.)
3. Modellere `GradientBoostingClassifier` veya `HistGradientBoostingClassifier` ekleyin. Rastgele ormanla karşılaştırın.
4. `sklearn.metrics.PrecisionRecallDisplay` ve `RocCurveDisplay` ile rastgele ormanın PR ve ROC eğrilerini çizin. İki grafikteki "iyimserlik" farkını yorumlayın.
5. `make_classification` çağrısında `weights` parametresini `[0.5, 0.5]`, `[0.9, 0.1]` ve `[0.999, 0.001]` yaparak deneyi tekrarlayın. Dengesizlik arttıkça doğruluk ve PR-AUC nasıl değişiyor?
6. `GridSearchCV` ile karar ağacının `max_depth` ve `min_samples_leaf` parametrelerini çapraz doğrulamayla seçin; seçilen modeli **yalnızca bir kez** test kümesinde değerlendirin.
7. Bilerek veri sızıntısı yapın: `StandardScaler`'ı bölmeden önce tüm veriye uygulayın ve sonucu boru hattıyla karşılaştırın. Bu veri setinde fark büyük mü? Neden bazı durumlarda çok büyük olabilir?

## Teslim

`labs/bolum-41/` dizinine model karşılaştırma tablonuzu, PR/ROC eğrilerinizi ve veri sızıntısı deneyinizin sonuçlarını ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-41`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
