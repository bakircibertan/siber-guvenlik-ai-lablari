# Bölüm 49: Veri Zehirleme, Arka Kapılar ve Mahremiyet Saldırıları

> Kısım V (Yapay Zekâ Güvenliği) · Seviye: **Orta-üst** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 49

## Hedef

Bu dizin, kitabın 49. bölümündeki laboratuvar çalışmalarının (Laboratuvar 49.1: Zehirleme ve mahremiyet deneyleri) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. LLM gerektiren adımlar için `LLM_ARKA_UC=ollama` (yerel) veya `anthropic`; varsayılan `sahte` arka uç API anahtarı olmadan çalışır.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `test_b49.py` | Otomatik testler (pytest) |
| `zehirleme_uyelik.py` | Bölüm 49: Arka kapı (tetikleyici) zehirlemesi ve üyelik çıkarımı saldırısı. |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-49 -q`

## Adımlar

**Laboratuvar 49.1: Zehirleme ve mahremiyet deneyleri**

1. **Arka kapı:** Bölümdeki deneyi çalıştırın. Tetikleyiciyi 1×1 piksel yapın ve farklı köşelere taşıyın. Arka kapının başarısı tetikleyicinin boyutuna ve konumuna nasıl bağlı? Zehirli eğitim örneklerinin birkaçını çizip insan gözüyle fark edilip edilemeyeceğini değerlendirin.
2. **Etiket çevirme:** Eğitim verisinin %5, %10, %20 ve %40'ının etiketlerini rastgele değiştirin (erişilebilirlik saldırısı). Temiz doğruluk nasıl değişiyor? Hedefsiz etiket gürültüsüne karşı modeller neden arka kapılardan çok daha dayanıklı?
3. **Basit bir tespit denemesi:** Zehirlenmiş modelde, "7" olarak etiketlenmiş eğitim örneklerinin gizli katman aktivasyonlarını (MLP'nin `coefs_` ve `intercepts_` değerleriyle elle hesaplayarak) k-ortalamalar ile iki kümeye ayırın. Zehirli örnekler ayrı bir küme oluşturuyor mu? (Aktivasyon kümeleme savunması.)
4. **Üyelik çıkarımı:** Bölümdeki deneyi bir MLP ile ve farklı `alpha` (düzenlileştirme) değerleriyle tekrarlayın. Saldırı AUC'si ile test doğruluğunu bir grafikte gösterin.
5. **Ezberleme:** Bölüm 45'teki bigram modelinin derlemine, içinde "API_ANAHTARI=sk-test-12345" geçen bir cümleyi beş kez ekleyin. Model "API_ANAHTARI=" ile başlatıldığında anahtarı ne sıklıkla üretiyor? Bunu LLM'lerin eğitim verisi ezberlemesiyle ilişkilendirin.

## Teslim

`labs/bolum-49/` dizinindeki arka kapı ve üyelik çıkarımı deneylerini çalıştırın; tetikleyici boyutu ve düzenlileştirme deneylerinizin grafiklerini ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Sonuçları tekrar sayısı ve güven aralığıyla raporladınız (tek bir deneme kanıt değildir).
- [ ] Her savunmanın neyi durdurduğunu ve neyi durdurmadığını ölçümle gösterdiniz.
- [ ] Depoya zararlı yük, çalışan jailbreak istemi veya gizli anahtar koymadınız.

## İleri adım

Deneyi farklı bir modelle (yerel ve ticari) tekrarlayın; farkları tabloya ekleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
