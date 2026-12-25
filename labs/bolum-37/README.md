# Bölüm 37: Güvenli Yazılım Geliştirme, Hukuk ve Etik

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 37

## Hedef

Bu dizin, kitabın 37. bölümündeki laboratuvar çalışmalarının (Laboratuvar 37.1: Kendi güvenlik hattınızı kurun) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `.pre-commit-config.yaml` | Depo köküne kopyalayın: pip install pre-commit && pre-commit install |
| `semgrep-kurallari.yml` | YAML yapılandırma |

## Adımlar

**Laboratuvar 37.1: Kendi güvenlik hattınızı kurun**

1. GitHub'da (veya GitLab'da) özel bir depo oluşturun ve içine Bölüm 29–30'daki zafiyetli Flask kod örneklerini, `requirements.txt` içinde bilerek eski bir `jinja2` sürümünü ve sahte bir AWS anahtarı (yukarıdaki örnekteki gibi `EXAMPLE` içeren) koyun.
2. Bu bölümdeki GitHub Actions iş akışını ekleyin ve bir pull request açarak hangi bulguların raporlandığını inceleyin.
3. Bulguları düzeltin: parametreli sorgular, argüman listeleri, güncel bağımlılıklar, gizli bilginin ortam değişkenine taşınması. İş akışının geçtiğini doğrulayın.
4. `pre-commit` aracını kurup gitleaks'i commit öncesi kanca olarak ekleyin; sahte bir anahtar içeren commit'in engellendiğini görün.
5. Syft ile projenizin (veya bir konteyner imajının) SBOM'unu üretin ve içeriğini inceleyin.
6. Kendi kurumsal veya kişisel web sitenize bir `security.txt` dosyası ekleyin (RFC 9116'daki alanlarla).

## Teslim

Bu laboratuvarın kendisi deponuzdur: `.github/workflows/` altındaki güvenlik hattını kendi deponuzda etkinleştirin ve geçen bir çalıştırmanın ekran görüntüsünü README'nize ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-37`.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
