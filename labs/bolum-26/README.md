# Bölüm 26: Güvenliğin Temel Kavramları, Risk ve Tehdit Modelleme

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 26

## Hedef

Bu dizin, kitabın 26. bölümündeki laboratuvar çalışmalarının (Laboratuvar 26.1: Risk kaydı ve tehdit modeli) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Adımlar

**Laboratuvar 26.1: Risk kaydı ve tehdit modeli**

1. Bölüm 20'deki Flask uygulamanız için (veya alıştırma 5'teki öğrenci not sistemi için) bir **veri akış diyagramı** çizin: dış varlıklar, süreçler, veri depoları, veri akışları ve güven sınırları. Açık kaynak **OWASP Threat Dragon** veya draw.io kullanabilirsiniz.
2. Her güven sınırını geçen veri akışı için STRIDE tablosu doldurun; en az 12 tehdit yazın.
3. Bu tehditlerden bir **risk kaydı** oluşturun: tehdit, varlık, zafiyet, olasılık (1–5), etki (1–5), risk puanı, mevcut kontroller, önerilen kontrol, risk işleme kararı, sorumlu. Ek A'daki şablonu kullanabilirsiniz.
4. MITRE ATT&CK Navigator'ı (çevrimiçi sürümü) açın; Linux sunucunuzu hedef alabilecek on tekniği seçip bir katman olarak kaydedin. Her teknik için Kısım I'de öğrendiğiniz bir tespit veya önleme yöntemini not edin.
5. NVD'de kullandığınız bir yazılımın (OpenSSH, Nginx) son bir yıldaki CVE'lerini bulun; her biri için CVSS, EPSS ve KEV durumuna bakıp bir önceliklendirme sırası çıkarın.

## Teslim

`labs/bolum-26/` dizinine veri akış diyagramını, STRIDE tablosunu, risk kaydını (CSV veya Markdown) ve ATT&CK Navigator katman dosyasını (JSON) ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-26`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
