# Bölüm 33: Zararlı Yazılımlar ve Zararlı Yazılım Analizi

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 33

## Hedef

Bu dizin, kitabın 33. bölümündeki laboratuvar çalışmalarının (Laboratuvar 33.1: Güvenli statik analiz ve YARA) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `entropi.py` | Bölüm 33: Blok entropisi ile paketleme/şifreleme işaretlerini görmek. |
| `ornek_fidye_notu.yar` | YARA kuralı |
| `pe_incele.py` | Bölüm 33: Meşru bir Windows programının (ör. notepad.exe) PE yapısını incelemek. |
| `test_b33.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-33 -q`

## Adımlar

**Laboratuvar 33.1: Güvenli statik analiz ve YARA**

Bu laboratuvar gerçek zararlı yazılım kullanmaz.

1. **EICAR test dosyası:** Antivirüs endüstrisinin, ürünleri test etmek için kullandığı standart, tamamen zararsız bir dizgi vardır. eicar.org'dan nasıl oluşturulacağını okuyun ve bir Windows sanal makinesinde oluşturun. Defender'ın tepkisini ve olay günlüğündeki kaydı inceleyin. (Bu dosya zararsızdır ama birçok güvenlik ürününü tetikler; kurum ağında oluşturmadan önce izin alın.)
2. Linux'ta `/bin/ls`, bir resim dosyası, bir ZIP arşivi ve `openssl enc` ile şifrelenmiş bir dosyanın `file` çıktılarını ve bu bölümdeki betikle entropi değerlerini karşılaştırın. Farkları yorumlayın.
3. `pip install pefile` ile `pefile` kütüphanesini kurun. Bir Windows sanal makinesinden aldığınız meşru bir programı (örneğin `notepad.exe`) depodaki `labs/bolum-33/pe_incele.py` ile inceleyin (`python3 pe_incele.py notepad.exe`): Program bölümleri, entropilerini ve içe aktarılan DLL'leri listeler. Hangi DLL'ler bu programın ne yaptığına dair ipucu veriyor?
4. `sudo apt install yara` ile YARA'yı kurun. Kendi oluşturduğunuz metin dosyalarına (birinde "dosyalariniz sifrelendi" ifadesi geçsin) karşı bölümdeki kuralın PE kontrolünü kaldırılmış bir sürümünü çalıştırın. Kuralı, yanlış pozitif üretmeyecek şekilde iyileştirin.
5. İleri adım: MalwareBazaar gibi araştırmacılara yönelik platformlardaki **raporları** (örnekleri indirmeden) okuyun; bir zararlı yazılım ailesi için bildirilen IOC'leri ve ATT&CK tekniklerini çıkarın. Bunları Acı Piramidi'ne yerleştirin.

## Teslim

`labs/bolum-33/` dizinindeki entropi ve YARA araçlarını tamamlayın. **Gerçek zararlı yazılım örneklerini asla depoya eklemeyin**; yalnızca özetlerini ve raporlara bağlantıları paylaşın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-33`.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
