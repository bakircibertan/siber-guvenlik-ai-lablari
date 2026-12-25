# Bölüm 48: Düşmanca Makine Öğrenmesi: Kaçınma Saldırıları

> Kısım V (Yapay Zekâ Güvenliği) · Seviye: **Orta-üst** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 48

## Hedef

Bu dizin, kitabın 48. bölümündeki laboratuvar çalışmalarının (Laboratuvar 48.1: Düşmanca örnekler üretmek) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. LLM gerektiren adımlar için `LLM_ARKA_UC=ollama` (yerel) veya `anthropic`; varsayılan `sahte` arka uç API anahtarı olmadan çalışır.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `fgsm.py` | Bölüm 48: FGSM ile kaçınma saldırısı ve aktarılabilirlik. |
| `test_b48.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-48 -q`

## Adımlar

**Laboratuvar 48.1: Düşmanca örnekler üretmek**

1. Bu bölümdeki FGSM kodunu çalıştırın. Saldırıya uğramış bir rakam görüntüsünü ve orijinalini `matplotlib` ile (`plt.imshow(x.reshape(8, 8), cmap="gray")`) yan yana çizin. İnsan gözüyle hangi rakam olduğunu hâlâ anlayabiliyor musunuz?
2. FGSM'i **hedefli** hale getirin: Tüm rakamları "0" olarak sınıflandırtmayı amaçlayın. (İpucu: Doğru etiket yerine hedef etiketin kaybını **azaltacak** yönde ilerleyin.) Hedefli saldırı için ne kadar büyük bir ε gerekiyor?
3. PGD'yi uygulayın (adım α = 0,01, 40 adım, ε = 0,1) ve aynı ε için FGSM ile karşılaştırın.
4. **Düşmanca eğitim:** Eğitim verisini FGSM örnekleriyle (ε = 0,1) genişletip yeni bir lojistik regresyon eğitin; ardından yeni modele karşı yeni FGSM örnekleri üreterek dayanıklılığını ölçün. Bu basit doğrusal modelde beklediğiniz iyileşmeyi görüyor musunuz? Göremiyorsanız, nedenini model kapasitesi kavramıyla açıklayın. Aynı deneyi daha büyük bir MLP ile (gradyanı sonlu farklarla tahmin ederek veya PyTorch kullanarak) tekrarlayın.
5. **Güvenlik problemi:** Bölüm 42'deki DGA modelini alın. Rastgele bir DGA alan adına, modeli "normal" demeye ikna edene kadar sık kullanılan Türkçe hece ve kelimeler ekleyen basit bir açgözlü (greedy) arama yazın. Kaç ekleme gerekti? Bu bir öznitelik uzayı mı yoksa problem uzayı saldırısı mı?
6. İsteğe bağlı: Adversarial Robustness Toolbox'u kurun ve bir PyTorch modeline karşı FGSM, PGD ve bir kara kutu saldırısı (HopSkipJump) çalıştırın; gereken sorgu sayılarını karşılaştırın.

## Teslim

`labs/bolum-48/` dizinindeki FGSM kodunu hedefli saldırı ve PGD ile genişletin; ε–doğruluk grafiklerinizi ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Sonuçları tekrar sayısı ve güven aralığıyla raporladınız (tek bir deneme kanıt değildir).
- [ ] Her savunmanın neyi durdurduğunu ve neyi durdurmadığını ölçümle gösterdiniz.
- [ ] Depoya zararlı yük, çalışan jailbreak istemi veya gizli anahtar koymadınız.

## İleri adım

Deneyi farklı bir modelle (yerel ve ticari) tekrarlayın; farkları tabloya ekleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
