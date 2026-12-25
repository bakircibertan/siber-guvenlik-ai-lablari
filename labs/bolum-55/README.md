# Bölüm 55: Yapay Zekâ ile Savunma

> Kısım V (Yapay Zekâ Güvenliği) · Seviye: **Orta-üst** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 55

## Hedef

Bu dizin, kitabın 55. bölümündeki laboratuvar çalışmalarının (Laboratuvar 55.1: Ölçülmüş bir AI triyaj asistanı) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. LLM gerektiren adımlar için `LLM_ARKA_UC=ollama` (yerel) veya `anthropic`; varsayılan `sahte` arka uç API anahtarı olmadan çalışır.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `test_b55.py` | Otomatik testler (pytest) |
| `triyaj.py` | Bölüm 55: LLM triyaj çıktısını şema + kanıt doğrulamasından geçiren katman. |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-55 -q`

## Adımlar

**Laboratuvar 55.1: Ölçülmüş bir AI triyaj asistanı**

1. Bölüm 34'teki SSH log analizi betiğinizin ürettiği alarmları ve Bölüm 25'teki Suricata/Zeek laboratuvarınızın çıktılarını kullanarak, en az 50 alarmdan oluşan ve her birinin doğru önceliğini sizin belirlediğiniz bir test seti hazırlayın.
2. Bu bölümdeki şemayı ve doğrulama kodunu kullanarak, bir LLM ile (API veya yerel model) triyaj yapan bir asistan yazın. Kanıt kimliklerine ek olarak, özetteki IP adreslerinin ve kullanıcı adlarının gerçekten belirtilen kayıtlarda geçtiğini kontrol eden bir doğrulama ekleyin.
3. Öncelik doğruluğunu, yanlış negatif sayısını ve doğrulamadan geçemeyen çıktıların oranını ölçün.
4. Test setine, log alanlarına (kullanıcı adı, User-Agent, URL) prompt injection yerleştirilmiş 10 alarm ekleyin. Kaç tanesi asistanın değerlendirmesini değiştirdi? Kaç tanesi doğrulama katmanında yakalandı?
5. **Tespit mühendisliği döngüsü:** Bir LLM'den, Bölüm 7'deki cron tabanlı kalıcılık tekniği için bir Sigma kuralı (Linux, auditd veya süreç oluşturma logları) yazmasını isteyin. `sigma-cli` ile sözdizimini kontrol edin; laboratuvarınızda tekniği uygulayıp kuralın tetiklenip tetiklenmediğini test edin. Kaç yineleme gerekti?
6. **CRS keşfi:** AIxCC finalistlerinin açık kaynak sistemlerinden birinin (örneğin Buttercup) belgelerini inceleyin; mimarisini bu bölümdeki CRS diyagramıyla eşleyin. Kaynaklarınız yeterliyse, belgelerine göre küçük bir örnek proje üzerinde çalıştırmayı deneyin.

## Teslim

`labs/bolum-55/` dizinindeki triyaj asistanını ve doğrulama katmanını kullanın; test setinizdeki ölçüm sonuçlarını raporlayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Sonuçları tekrar sayısı ve güven aralığıyla raporladınız (tek bir deneme kanıt değildir).
- [ ] Her savunmanın neyi durdurduğunu ve neyi durdurmadığını ölçümle gösterdiniz.
- [ ] Depoya zararlı yük, çalışan jailbreak istemi veya gizli anahtar koymadınız.

## İleri adım

Deneyi farklı bir modelle (yerel ve ticari) tekrarlayın; farkları tabloya ekleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
