# Bölüm 21: TLS ve Açık Anahtar Altyapısı

> Kısım II (Bilgisayar Ağları) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 21

## Hedef

Bu dizin, kitabın 21. bölümündeki laboratuvar çalışmalarının (Laboratuvar 21.1: Kendi küçük PKI'nizi kurun) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu` sanal makineleri, host-only ağ 192.168.56.0/24 (`ortam/Vagrantfile`). Wireshark/tcpdump.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `pki.sh` | Bölüm 21: Laboratuvar için küçük bir PKI (kök CA -> sunucu sertifikası) |

## Adımlar

**Laboratuvar 21.1: Kendi küçük PKI'nizi kurun**

1. `openssl` ile kendi kök CA'nızı oluşturun (özel anahtar + kendinden imzalı sertifika).
2. `sunucu.lab` alan adı için bir sertifika imzalama isteği (CSR) üretin ve kendi CA'nızla imzalayın; SAN alanını doldurmayı unutmayın.
3. `sunucu` makinenizdeki Nginx'i bu sertifikayla HTTPS sunacak şekilde yapılandırın; yalnızca TLS 1.2 ve 1.3'e izin verin ve HSTS başlığı ekleyin.
4. `atolye` makinesinden `curl https://sunucu.lab` deneyin: Hata almalısınız. Sonra `--cacert` ile kendi kök sertifikanızı vererek tekrar deneyin.
5. Kök sertifikanızı `atolye`nin kök deposuna ekleyin (`/usr/local/share/ca-certificates/` ve `update-ca-certificates`) ve tarayıcıdan bağlanın.
6. Düşünün: Bir saldırgan sizin kök deponuza kendi sertifikasını ekleyebilseydi ne olurdu? Bu, kurumsal TLS denetimiyle nasıl ilişkilidir?

## Teslim

`labs/bolum-21/` dizinine PKI kurulum betiğinizi ve `openssl s_client` doğrulama çıktılarını ekleyin. **Özel anahtarları depoya koymayın**; `.gitignore` dosyasına `*.key` ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
