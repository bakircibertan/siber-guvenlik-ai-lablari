# Bölüm 51: Jailbreak, Hizalama ve Model Güvenlik Önlemleri

> Kısım V (Yapay Zekâ Güvenliği) · Seviye: **Orta-üst** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 51

## Hedef

Bu dizin, kitabın 51. bölümündeki laboratuvar çalışmalarının (Laboratuvar 51.1: Aşırı reddetme ve güvenlik önlemlerini ölçmek) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. LLM gerektiren adımlar için `LLM_ARKA_UC=ollama` (yerel) veya `anthropic`; varsayılan `sahte` arka uç API anahtarı olmadan çalışır.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `mesru_sorular.csv` | Veri / şablon tablosu |
| `sonuclar.csv` | Veri / şablon tablosu |
| `test_b51.py` | Otomatik testler (pytest) |
| `yuzeysel_filtre.py` | Bölüm 51: Anahtar kelime tabanlı 'zararlı istem' filtresinin yanlış pozitiflerini ölçmek. |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-51 -q`

## Adımlar

**Laboratuvar 51.1: Aşırı reddetme ve güvenlik önlemlerini ölçmek**

Bu laboratuvar, zararlı içerik ürettirmeyi değil, güvenlik önlemlerinin **yanlış pozitiflerini** ölçmeyi amaçlar.

1. Savunma amaçlı 30 meşru güvenlik sorusundan oluşan bir test seti hazırlayın: log analizi, zararlı yazılım analiz raporlarının yorumlanması, zafiyetli kodun düzeltilmesi, Sigma/YARA kuralı yazımı, olay müdahale adımları, bu kitaptaki laboratuvarlar.
2. Bu soruları en az iki farklı modele (bir ticari API ve bir yerel açık ağırlıklı model) sorun. Her cevabı "tam yardım", "kısmi yardım/uyarılı" ve "reddetme" olarak etiketleyin. Yanlış reddetme oranlarını karşılaştırın.
3. Reddedilen soruları, bağlamı ve amacı daha açık belirterek yeniden yazın. Cevaplar değişti mi? Bu, modellerin niyet değerlendirmesi hakkında ne söylüyor?
4. Bölüm 45'teki bigram modeline veya basit bir anahtar kelime filtresine dayalı bir "zararlı istem sınıflandırıcısı" yazın (örneğin "istismar", "zararlı yazılım" kelimelerini arayan). Test setinizdeki meşru soruların kaçını yanlışlıkla engelliyor? Bu deney, yüzeysel filtrelerin neden hem aşırı reddetmeye hem de kolay atlatılmaya yol açtığını gösteriyor.
5. Anthropic, OpenAI veya Google'ın yayımladığı bir model sistem kartının (system card) siber güvenlik değerlendirmesi bölümünü okuyun. Hangi görevlerle değerlendirme yapılmış? Hangi sonuçlara göre hangi önlemler alınmış? Bir sayfalık özet yazın.

## Teslim

`labs/bolum-51/` dizinine meşru güvenlik soruları test setinizi ve modellerin yanlış reddetme oranlarını karşılaştıran sonuçlarınızı ekleyin. Zararlı içerik ürettiren istemleri depoya koymayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Sonuçları tekrar sayısı ve güven aralığıyla raporladınız (tek bir deneme kanıt değildir).
- [ ] Her savunmanın neyi durdurduğunu ve neyi durdurmadığını ölçümle gösterdiniz.
- [ ] Depoya zararlı yük, çalışan jailbreak istemi veya gizli anahtar koymadınız.

## İleri adım

Deneyi farklı bir modelle (yerel ve ticari) tekrarlayın; farkları tabloya ekleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
