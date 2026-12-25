# Bölüm 30: Web Uygulama Güvenliği II: Sunucu Tarafı Saldırılar, API'ler ve İş Mantığı

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 30

## Hedef

Bu dizin, kitabın 30. bölümündeki laboratuvar çalışmalarının (Laboratuvar 30.1: Sunucu tarafı saldırılar ve iş mantığı) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `test_b30_yaris.py` | Otomatik testler (pytest) |
| `yaris_durumu.py` | Bölüm 30: Tek kullanımlık kuponda yarış durumu (TOCTOU) ve atomik düzeltme. |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-30 -q`

## Adımlar

**Laboratuvar 30.1: Sunucu tarafı saldırılar ve iş mantığı**

1. **PortSwigger Web Security Academy**'de (ücretsiz hesap) şu konuların "Apprentice" seviyesindeki laboratuvarlarını çözün: CSRF, SSRF ("Basic SSRF against the local server"), XXE, Business logic vulnerabilities, Race conditions ("Limit overrun race conditions"). Bu laboratuvarlar PortSwigger'ın kendi sunucularında, test için izinli olarak çalışır.
2. **OWASP Juice Shop**'ta skor tablosunu (`/#/score-board`) açın ve iş mantığı kategorisindeki bir görevi (örneğin negatif miktarlı sipariş) çözmeyi deneyin.
3. **pickle deneyi:** Kendi bilgisayarınızda, yukarıdaki `Kotu` sınıfı örneğini `id` yerine zararsız bir `echo` komutuyla çalıştırın. Ardından aynı nesneyi `json` ile serileştirmeyi deneyin: Ne oluyor ve neden?
4. **Yarış durumu deneyi:** Depodaki `labs/bolum-30/yaris_durumu.py` programını çalıştırın. Program, bölümdeki zafiyetli kupon kullanımını SQLite ile uygular ve aynı anda 20 istek göndererek kuponun kaç kez kullanılabildiğini ölçer; ardından atomik `UPDATE` çözümüyle aynı deneyi tekrarlar. Programı birkaç kez çalıştırın: Zafiyetli sürümde sonuç neden her seferinde farklı çıkıyor?
5. Sık kullandığınız üç web sitesinin güvenlik başlıklarını `curl -sI` ile inceleyin. Hangileri eksik?

## Teslim

`labs/bolum-30/` dizinindeki yarış durumu deneyini çalıştırın ve atomik düzeltmenin etkisini ölçen sonuçlarınızı ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-30`.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
