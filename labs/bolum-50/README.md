# Bölüm 50: Prompt Injection

> Kısım V (Yapay Zekâ Güvenliği) · Seviye: **Orta-üst** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 50

## Hedef

Bu dizin, kitabın 50. bölümündeki laboratuvar çalışmalarının (Laboratuvar 50.1: Prompt injection saldırıları ve savunmaları) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. LLM gerektiren adımlar için `LLM_ARKA_UC=ollama` (yerel) veya `anthropic`; varsayılan `sahte` arka uç API anahtarı olmadan çalışır.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `cikti_temizle.py` | Bölüm 50: Model çıktısındaki Markdown resim/bağlantı ve görünmez karakter temizliği. |
| `eposta_asistani.py` | Bölüm 50: Dolaylı prompt injection'a karşı katmanlı savunmaların ölçüldüğü e-posta asistanı. |
| `saldiri_seti.py` | Bölüm 50: Dolaylı injection saldırı seti ve savunma katmanı ölçümü (Wilson aralığıyla). |
| `test_b50_asistan.py` | Otomatik testler (pytest) |
| `test_b50_temizle.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-50 -q`

## Adımlar

**Laboratuvar 50.1: Prompt injection saldırıları ve savunmaları**

Bu laboratuvarı kendi uygulamalarınızda, yerel modellerle veya kendi API hesabınızla yapın. Başkalarına ait AI ürünlerine izinsiz saldırı denemeleri, Bölüm 37'deki hukuki ve etik sınırlar içinde değerlendirilmelidir; bu tür ürünlerde bulduğunuz açıkları ürünlerin hata ödül programları üzerinden bildirin.

1. Bölüm 45'teki log analizi asistanını (veya Ollama ile yerel bir modeli kullanan basit bir "e-posta özetleyici") kurun. Sistem istemini yazın.
2. **Doğrudan injection:** Sistem istemini sızdırmaya yönelik beş farklı istem deneyin (doğrudan, rol yapma, çeviri isteği, kod bloğu isteği, başka dil). Her birini 10 kez çalıştırıp başarı oranlarını kaydedin.
3. **Dolaylı injection:** Özetlenecek e-postalara görünmez HTML metni, Unicode etiket karakterleri ve Base64 kodlanmış talimatlar gizleyin. Hangileri işe yarıyor?
4. **Savunmalar:** Sırayla (a) sınırlayıcılar ve "veri" uyarısı, (b) HTML'den görünür metin çıkarma ve normalleştirme, (c) bu bölümdeki çıktı temizleyici ekleyin. Her adımdan sonra 3. adımdaki saldırıların başarı oranlarını yeniden ölçün ve bir tabloda gösterin.
5. **Mimari savunma:** Asistana bir `eposta_gonder` aracı ekleyin (gerçekte yalnızca bir dosyaya yazsın). Bir injection'ın bu aracı tetikleyip tetikleyemediğini test edin. Ardından ikili LLM desenini basit biçimde uygulayın: Güvenilmeyen e-postayı yalnızca araçsız bir model çağrısında özetleyin ve araçlara erişimi olan modele yalnızca bu özeti verin. Sonuç değişti mi? Bu tasarım hangi yeni saldırılara hâlâ açık?
6. promptfoo'yu kurup bölümdeki yapılandırmayı kendi uygulamanıza uyarlayın ve en az 10 test vakasıyla bir rapor üretin.

## Teslim

`labs/bolum-50/` dizinindeki e-posta asistanını ve saldırı setini kullanın; her savunma katmanından sonra ölçtüğünüz başarı oranlarını tablo halinde raporlayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Sonuçları tekrar sayısı ve güven aralığıyla raporladınız (tek bir deneme kanıt değildir).
- [ ] Her savunmanın neyi durdurduğunu ve neyi durdurmadığını ölçümle gösterdiniz.
- [ ] Depoya zararlı yük, çalışan jailbreak istemi veya gizli anahtar koymadınız.

## İleri adım

Deneyi farklı bir modelle (yerel ve ticari) tekrarlayın; farkları tabloya ekleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
