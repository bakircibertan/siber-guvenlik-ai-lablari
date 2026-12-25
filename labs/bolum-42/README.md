# Bölüm 42: Güvenlik Verisiyle Makine Öğrenmesi

> Kısım IV (Python ve Yapay Zekâ) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 42

## Hedef

Bu dizin, kitabın 42. bölümündeki laboratuvar çalışmalarının (Laboratuvar 42.1: Güvenlik verisiyle uçtan uca ML) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. GPU gerekmez.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `anomali.py` | Bölüm 42: Isolation Forest ile kullanıcı davranışı anomalisi (UEBA'nın oyuncak sürümü). |
| `dga.py` | Bölüm 42: Karakter n-gram tabanlı DGA alan adı tespiti. |
| `test_b42.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-42 -q`

## Adımlar

**Laboratuvar 42.1: Güvenlik verisiyle uçtan uca ML**

1. **DGA projesi:** Bu bölümdeki deneyi yeniden üretin. Kendi kelime listenizi (en az 300 Türkçe ve İngilizce kelime) oluşturun; normal alan adlarını bu kelimelerden, DGA alan adlarını rastgele harflerden ve MD5 tabanlı bir üreteçten üretin. Modeli eğitin ve en ayırt edici n-gramları listeleyin.
2. Test kümesinin normal/DGA oranını 1000:1 yapacak şekilde yeniden örnekleyin ve kesinliği yeniden hesaplayın. Sonucu Bölüm 40'taki Bayes hesabıyla karşılaştırın.
3. Kelime tabanlı bir DGA üreteci yazın ve modelin bu aileyi yakalayamadığını doğrulayın. Ardından bu aileden örnekleri eğitime ekleyip tekrar deneyin. Model şimdi hangi normal alan adlarında yanılmaya başlıyor?
4. **Anomali tespiti:** Isolation Forest deneyini kendi sentetik verinizle yapın. `contamination` parametresini 0,001, 0,01 ve 0,05 yaparak yanlış pozitif sayısının nasıl değiştiğini gözlemleyin. D oturumunu yakalayabilmek için hangi özniteliğe ihtiyaç olurdu? Bu özniteliği ekleyip deneyin.
5. **Gerçek veri:** Splunk BOTS veya OTRF Security Datasets projelerinden küçük bir veri setini indirin, pandas ile yükleyin ve en az üç keşifsel soru sorun (en çok olay üreten kaynaklar, saatlik dağılım, nadir süreç adları).
6. İleri adım: EMBER veri setinin belgelerini okuyun ve hangi öznitelik gruplarını içerdiğini Bölüm 33'teki statik analiz kavramlarıyla eşleyin.

## Teslim

`labs/bolum-42/` dizinindeki DGA ve anomali tespiti kodlarını kullanın; kelime tabanlı DGA'ya karşı iyileştirme denemelerinizi ve sonuçlarını raporlayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-42`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
