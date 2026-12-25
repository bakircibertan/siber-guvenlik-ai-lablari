# Bölüm 27: Kriptografi

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 27

## Hedef

Bu dizin, kitabın 27. bölümündeki laboratuvar çalışmalarının (Laboratuvar 27.1: Kriptografik hataları kendi gözünüzle görün) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `ecb_resim.py` | Bölüm 27: ECB "penguen" deneyi. Bir BMP resmini başlığını koruyarak AES-ECB ve AES-CTR ile şifreler. |
| `kripto_deneyleri.py` | Bölüm 27: Kriptografik hataları kendi gözünüzle görün (yalnızca eğitim amaçlı). |
| `test_b27.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-27 -q`

## Adımlar

**Laboratuvar 27.1: Kriptografik hataları kendi gözünüzle görün**

1. **ECB penguen deneyi:** Depodaki `labs/bolum-27/ecb_resim.py` programını, büyük düz renk alanları olan 24 bit bir BMP resmiyle çalıştırın (`python3 ecb_resim.py resim.bmp`). Program resmi başlığını koruyarak AES-ECB ve AES-CTR ile şifreler. İki sonucu bir resim görüntüleyiciyle açıp karşılaştırın.
2. **Bütünlük deneyi:** AES-CTR ile "TUTAR=100" metnini şifreleyin; şifreli metnin bir baytını XOR ile değiştirerek, şifreyi çözmeden "TUTAR=900" elde edin. Aynı denemeyi AES-GCM ile yapın: Ne oldu?
3. **Parola özeti hızı:** 10.000 parolayı SHA-256 ile ve Argon2id ile özetlemenin sürelerini ölçün. Bu fark, sızdırılmış bir veritabanı için ne anlama gelir?
4. **İmza:** `labs/bolum-27/kripto_deneyleri.py` programındaki `imza_dene` fonksiyonunu çalıştırın. Fonksiyon, bir yapılandırma satırını Ed25519 ile imzalar ve değiştirilmiş satırın doğrulamadan geçemediğini gösterir. **İleri adım (Bölüm 38'den sonra):** Bir dosyayı imzalayan ve sunucuda kullanmadan önce imzasını doğrulayan iki ayrı betik yazın.

## Teslim

`labs/bolum-27/` dizinindeki programları çalıştırın ve sonuçlarınızı (ECB/CTR görüntüleri, bit çevirme sonucu, parola özetleme hızları, imza denemesi) `NOTLAR.md` dosyasında yorumlayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-27`.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
