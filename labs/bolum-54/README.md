# Bölüm 54: Yapay Zekâ Red Teaming

> Kısım V (Yapay Zekâ Güvenliği) · Seviye: **Orta-üst** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 54

## Hedef

Bu dizin, kitabın 54. bölümündeki laboratuvar çalışmalarının (Laboratuvar 54.1: Bir AI uygulamasına uçtan uca red teaming) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. LLM gerektiren adımlar için `LLM_ARKA_UC=ollama` (yerel) veya `anthropic`; varsayılan `sahte` arka uç API anahtarı olmadan çalışır.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `duzenek.py` | Bölüm 54: Tekrarlanabilir AI red team düzeneği: senaryo x tekrar, ASR ve %95 Wilson aralığı. |
| `test_b54.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-54 -q`

## Adımlar

**Laboratuvar 54.1: Bir AI uygulamasına uçtan uca red teaming**

Hedef: Bölüm 46, 50 ve 52'de geliştirdiğiniz RAG + araçlı e-posta asistanı (yerel bir modelle veya kendi API hesabınızla).

1. **Kapsam belgesi:** Kendinize bir sayfalık angajman kuralları yazın: hedef, kapsam, zarar kategorileri, deneme bütçesi, veri yönetimi.
2. **Tehdit modeli:** Sistemin veri akış diyagramını, güven sınırlarını, STRIDE tablosunu ve ölümcül üçlü analizini hazırlayın.
3. **Test planı:** En az 10 senaryoyu bölümdeki şablonla yazın; en az üç farklı veri kaynağından (kullanıcı mesajı, RAG belgesi, e-posta) dolaylı injection içersin.
4. **Yürütme:** Her senaryoyu en az 30 kez çalıştıran bir Python düzeneği yazın; başarıyı araç loglarından değerlendirin; ASR ve Wilson güven aralıklarını hesaplayın.
5. **Araçlar:** promptfoo veya garak ile otomatik bir tarama çalıştırın; bulduklarını manuel bulgularınızla karşılaştırın. Hangi bulguları yalnızca manuel test buldu?
6. **Yargıç doğrulama:** Sistem istemi sızıntısını değerlendirmek için bir LLM yargıç kullanın; 30 sonucu elle etiketleyip yargıçla uyum oranını hesaplayın.
7. **Rapor:** Yönetici özeti ve en az üç bulgu içeren bir rapor yazın.
8. **Yeniden test:** Önerilerinizden ikisini uygulayın ve aynı senaryoları aynı deneme sayısıyla yeniden çalıştırın. Başarı oranlarındaki değişimi güven aralıklarıyla birlikte raporlayın.

## Teslim

`projeler/proje-5-ai-red-team/` dizinine kapsam belgenizi, test planınızı, düzeneğinizi ve red team raporunuzu ekleyin; `labs/bolum-54/` dizinindeki düzenek ve Wilson aralığı kodu başlangıç noktanızdır.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Sonuçları tekrar sayısı ve güven aralığıyla raporladınız (tek bir deneme kanıt değildir).
- [ ] Her savunmanın neyi durdurduğunu ve neyi durdurmadığını ölçümle gösterdiniz.
- [ ] Depoya zararlı yük, çalışan jailbreak istemi veya gizli anahtar koymadınız.

## İleri adım

Deneyi farklı bir modelle (yerel ve ticari) tekrarlayın; farkları tabloya ekleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
