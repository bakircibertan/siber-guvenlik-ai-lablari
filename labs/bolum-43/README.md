# Bölüm 43: Derin Öğrenme ve Sinir Ağları

> Kısım IV (Python ve Yapay Zekâ) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 43

## Hedef

Bu dizin, kitabın 43. bölümündeki laboratuvar çalışmalarının (Laboratuvar 43.1: Sinir ağlarını içeriden tanımak) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. GPU gerekmez.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `xor_numpy.py` | Bölüm 43: NumPy ile sıfırdan sinir ağı (XOR). |

## Adımlar

**Laboratuvar 43.1: Sinir ağlarını içeriden tanımak**

1. NumPy XOR ağını çalıştırın. Gizli katman boyutunu 2, 4 ve 16 yaparak; öğrenme oranını 0,05 ve 2,0 yaparak deneyin. Hangi ayarlarda öğrenme başarısız oluyor? Rastgele tohum (`default_rng(0)`) değiştiğinde sonuç değişiyor mu?
2. NumPy ağına ikinci bir gizli katman ekleyin ve geri yayılım kodunu buna göre genişletin. (Zor ama çok öğretici bir alıştırma.)
3. PyTorch'un CPU sürümünü kurun ve PyTorch XOR örneğini çalıştırın. `torch.tensor(0.0, requires_grad=True)` örneğini `w = 1.0` ve `w = 5.0` için tekrarlayıp gradyanları Bölüm 40'taki türev formülüyle doğrulayın.
4. Bölüm 41'deki sentetik ağ akışı veri setini (`make_classification`) PyTorch tensörlerine dönüştürün ve bölümdeki erken durdurmalı eğitim koduyla bir MLP eğitin. PR-AUC değerini rastgele ormanla karşılaştırın. Tablo verisinde derin öğrenme gerçekten daha mı iyi?
5. **Otomatik kodlayıcı ile anomali tespiti:** Bölüm 42'deki sentetik oturum verisindeki **normal** oturumlarla küçük bir otomatik kodlayıcı (4 → 2 → 4) eğitin. Eklenen dört özel oturumun yeniden üretim hatalarını normal oturumlarınkiyle karşılaştırın. Sonuç Isolation Forest'tan farklı mı?
6. Bir PyTorch modelini `torch.save` ile kaydedin; aynı modeli `safetensors` kütüphanesiyle (`pip install safetensors`) kaydedip dosya içeriklerini (`strings`, `xxd`) karşılaştırın. Hangisinin içinde Python nesne yapısına dair izler var?

## Teslim

`labs/bolum-43/` dizinine NumPy sinir ağınızı (iki gizli katmanlı sürüm dahil) ve otomatik kodlayıcı deneyinizi ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-43`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
