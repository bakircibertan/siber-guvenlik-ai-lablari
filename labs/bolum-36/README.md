# Bölüm 36: Bulut ve Konteyner Güvenliği

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 36

## Hedef

Bu dizin, kitabın 36. bölümündeki laboratuvar çalışmalarının (Laboratuvar 36.1: Konteyner yalıtımını keşfetmek) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+. Docker; Kubernetes adımları için kind veya minikube.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `Dockerfile` | Bölüm 36: Root olmayan kullanıcıyla çalışan minimal Python imajı |
| `app.py` |  |
| `calistir.sh` | Bölüm 36 ve 52: Güvenli konteyner çalıştırma seçenekleri |
| `k8s/agpolitikasi.yaml` | 1) Ad alanında varsayılan olarak tüm giriş ve çıkış trafiğini reddet |
| `k8s/pod-guvenli.yaml` | Kubernetes manifesti |
| `k8s/rbac-rol.yaml` | Kubernetes manifesti |

## Adımlar

**Laboratuvar 36.1: Konteyner yalıtımını keşfetmek**

Bu laboratuvarı yalnızca kendi sanal makinenizde yapın.

1. Docker'ı kurun (Bölüm 8). Bölümdeki `ps aux; hostname; id` ve `CapEff` komutlarını çalıştırın. `--privileged` ile ve `--cap-drop ALL` ile farkı gözlemleyin; maskeleri `capsh --decode` ile çözün.
2. **docker.sock riskini görün:** `docker run --rm -it -v /var/run/docker.sock:/var/run/docker.sock docker:cli sh` ile Docker CLI içeren bir konteyner başlatın. Konteynerin içinden `docker ps` çalıştırın: Ana sistemdeki tüm konteynerleri görüyor ve yönetebiliyor musunuz? Bu konteyneri ele geçiren bir saldırganın ne yapabileceğini yazın (kendi sisteminiz dışında denemeyin).
3. Bölümdeki Dockerfile ile root olmayan bir imaj oluşturun; `docker run ... id` ile kullanıcıyı doğrulayın.
4. **Trivy** ile `python:3.12`, `python:3.12-slim` ve `python:3.12-alpine` imajlarını tarayın; kritik ve yüksek zafiyet sayılarını tabloya dökün. Ayrıca `trivy config .` ile kendi Dockerfile'ınızı yanlış yapılandırmalar için tarayın.
5. **kind** (Kubernetes in Docker) ile yerel bir küme kurun (ağ politikası desteği için Calico'yu kind belgelerindeki yönergelerle ekleyin). Bir ad alanında `web` ve `veritabani` etiketli iki pod çalıştırın. Ağ politikası uygulamadan önce ve sonra pod'lar arası bağlantıyı (`kubectl exec ... -- wget -qO- ...`) test edin.
6. Ad alanına `restricted` Pod Security Standard etiketini ekleyin ve root olarak çalışan bir pod oluşturmayı deneyin. Hata mesajını inceleyin.
7. İleri adım: Bir bulut sağlayıcının ücretsiz katmanında bir test hesabı açın, Prowler'ı çalıştırın ve ilk 10 bulguyu inceleyin. (Faturalandırma uyarıları kurmayı ve işiniz bitince kaynakları silmeyi unutmayın.)

## Teslim

`labs/bolum-36/` dizinindeki güvenli Dockerfile, çalıştırma betiği ve Kubernetes ağ politikası dosyalarını kullanın; Trivy karşılaştırma tablonuzu ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-36`.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
