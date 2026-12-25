# Bölüm 28: Kimlik Doğrulama ve Yetkilendirme

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 28

## Hedef

Bu dizin, kitabın 28. bölümündeki laboratuvar çalışmalarının (Laboratuvar 28.1: Kimlik doğrulama ve yetkilendirme hatalarını keşfetmek) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `fatura_uygulamasi.py` | Bölüm 28: IDOR (BOLA) zafiyeti ve düzeltmesi. YALNIZCA 127.0.0.1'de çalıştırın. |
| `test_b28_idor.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-28 -q`

## Adımlar

**Laboratuvar 28.1: Kimlik doğrulama ve yetkilendirme hatalarını keşfetmek**

Bu laboratuvarı yalnızca kendi bilgisayarınızda, kasıtlı olarak zafiyetli bırakılmış eğitim uygulamalarıyla yapın.

1. **OWASP Juice Shop**'u Docker ile başlatın: `docker run --rm -p 3000:3000 bkimminich/juice-shop` ve tarayıcıda `http://localhost:3000` adresini açın.
2. Bir hesap oluşturup giriş yapın. Tarayıcı geliştirici araçlarında (F12 → Application/Depolama) oturum belirtecini bulun. JWT mi? Başlık ve yükünü `base64 -d` ile çözün. İçinde hangi bilgiler var? Bunların orada olması bir sorun mu?
3. Geliştirici araçlarının Ağ sekmesinde, sepetinizi görüntülerken yapılan API isteğini bulun. URL'deki sepet numarasını değiştirmek ne sonuç veriyor? Bu hangi zafiyet türüdür?
4. Depodaki `labs/bolum-28/fatura_uygulamasi.py` uygulamasını önce zafiyetli (`python3 fatura_uygulamasi.py`), sonra düzeltilmiş (`--guvenli`) olarak çalıştırın. Ayşe'nin belirteciyle (`curl -H "Authorization: Bearer tok-ayse" http://127.0.0.1:5028/api/faturalar/1042`) Mehmet'in faturasını isteyin ve iki sürümün yanıtlarını karşılaştırın. Koddaki tek fark olan satırı bulun. **İleri adım (Bölüm 38-39'dan sonra):** Aynı deseni `/notlar/<id>` uç noktalı kendi uygulamanızda yazın.
5. `pyotp` ile bir TOTP gizli değeri üretin, telefonunuzdaki doğrulama uygulamasına QR kod (veya elle girilen değer) ile ekleyin ve iki tarafın aynı kodu ürettiğini doğrulayın.

## Teslim

`labs/bolum-28/` dizinindeki IDOR'a açık ve düzeltilmiş Flask uygulamalarını çalıştırın; testlerin (`pytest`) zafiyetli sürümde başarısız, düzeltilmiş sürümde başarılı olduğunu gösterin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-28`.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
