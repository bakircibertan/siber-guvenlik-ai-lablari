# Bölüm 47: Yapay Zekâ Güvenliğine Giriş ve Tehdit Ortamı

> Kısım V (Yapay Zekâ Güvenliği) · Seviye: **Orta-üst** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 47

## Hedef

Bu dizin, kitabın 47. bölümündeki laboratuvar çalışmalarının (Laboratuvar 47.1: AI sistem envanteri ve tehdit modeli) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. LLM gerektiren adımlar için `LLM_ARKA_UC=ollama` (yerel) veya `anthropic`; varsayılan `sahte` arka uç API anahtarı olmadan çalışır.

## Adımlar

**Laboratuvar 47.1: AI sistem envanteri ve tehdit modeli**

1. Kullandığınız (veya kurumunuzda kullanılan) beş yapay zekâ aracını veya özelliğini listeleyin: sohbet asistanları, kod asistanları, e-posta ve belge özetleyiciler, tarayıcı eklentileri, AI özellikli SaaS ürünleri. Her biri için şunları tablolaştırın: Hangi verilere erişiyor? Hangi eylemleri yapabiliyor? Verileriniz nereye gidiyor? Kimin hesabıyla/yetkisiyle çalışıyor?
2. Her araç için ölümcül üçlü analizini yapın.
3. MITRE ATLAS web sitesinde, bir LLM uygulamasını ilgilendiren üç tekniği ve bir örnek olayı (case study) inceleyin; özetleyin.
4. OWASP LLM Top 10 (2025) belgesini indirin. Bu bölümdeki İK asistanı için her riskin geçerli olup olmadığını ve neden olduğunu bir tabloda değerlendirin.
5. Bölümdeki İK asistanı yerine, bir **SOC triage ajanı** (alarmları okuyan, SIEM'de sorgu yapan ve bilet açan) için Shostack'ın dört sorusuyla tam bir tehdit modeli yazın: veri akış diyagramı, güven sınırları, STRIDE tablosu ve önlemler.

## Teslim

`labs/bolum-47/` dizinine AI envanterinizi (`sablonlar/ai-envanteri.csv`) ve SOC triyaj ajanı için tehdit modelinizi (`sablonlar/tehdit-modeli.md`) ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Sonuçları tekrar sayısı ve güven aralığıyla raporladınız (tek bir deneme kanıt değildir).
- [ ] Her savunmanın neyi durdurduğunu ve neyi durdurmadığını ölçümle gösterdiniz.
- [ ] Depoya zararlı yük, çalışan jailbreak istemi veya gizli anahtar koymadınız.

## İleri adım

Deneyi farklı bir modelle (yerel ve ticari) tekrarlayın; farkları tabloya ekleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
