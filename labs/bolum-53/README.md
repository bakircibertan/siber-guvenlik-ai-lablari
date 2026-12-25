# Bölüm 53: Yapay Zekâ Tedarik Zinciri Güvenliği

> Kısım V (Yapay Zekâ Güvenliği) · Seviye: **Orta-üst** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 53

## Hedef

Bu dizin, kitabın 53. bölümündeki laboratuvar çalışmalarının (Laboratuvar 53.1: Model dosyalarını güvenle incelemek) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. LLM gerektiren adımlar için `LLM_ARKA_UC=ollama` (yerel) veya `anthropic`; varsayılan `sahte` arka uç API anahtarı olmadan çalışır.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `aibom.cdx.json` | JSON belge |
| `pickle_tarayici.py` | Bölüm 53: İzin listesi tabanlı pickle tarayıcı. Dosyayı ASLA yüklemez; yalnızca işlem kodlarını okur. |
| `test_b53_pickle.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-53 -q`

## Adımlar

**Laboratuvar 53.1: Model dosyalarını güvenle incelemek**

1. Bölümdeki kodla `model.pkl` dosyasını oluşturun ve `pickletools.dis` ile inceleyin. Dosyayı **yalnızca** ağsız, yetkisiz bir konteynerde (Bölüm 52'deki `docker run` komutuyla) `pickle.load` ile açıp komutun çalıştığını görün.
2. `pickletools.genops` ile dosyadaki `GLOBAL` ve `STACK_GLOBAL` talimatlarını listeleyen ve bir izin listesi (örneğin yalnızca `collections.OrderedDict`, `torch._utils._rebuild_tensor_v2` gibi beklenen fonksiyonlar) dışındaki her içe aktarmayı işaretleyen basit bir tarayıcı yazın. Neden izin listesi yaklaşımı kara listeden daha güvenlidir?
3. `pip install modelscan` (veya `fickling`) ile aynı dosyayı tarayın ve sonuçları kendi tarayıcınızla karşılaştırın.
4. PyTorch kuruluysa küçük bir modeli hem `torch.save` hem `safetensors` ile kaydedin; iki dosyayı `xxd | head` ile karşılaştırın ve safetensors dosyasının JSON başlığını okuyun.
5. Bölüm 46 ve 52'deki MCP sunucunuz ve RAG uygulamanız için CycloneDX biçiminde basit bir AIBOM taslağı hazırlayın: kullanılan model(ler), gömme modeli, Python bağımlılıkları, MCP sunucuları ve veri kaynakları.
6. Kendi laboratuvar ağınızda Ollama kurulu bir makinede `ss -tlnp` ile servisin hangi adrese bağlı olduğunu kontrol edin (Bölüm 25). Servisi yalnızca `127.0.0.1`'e bağlayacak şekilde yapılandırın.

## Teslim

`labs/bolum-53/` dizinindeki izin listesi tabanlı pickle tarayıcısını tamamlayın ve AIBOM taslağınızı ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Sonuçları tekrar sayısı ve güven aralığıyla raporladınız (tek bir deneme kanıt değildir).
- [ ] Her savunmanın neyi durdurduğunu ve neyi durdurmadığını ölçümle gösterdiniz.
- [ ] Depoya zararlı yük, çalışan jailbreak istemi veya gizli anahtar koymadınız.

## İleri adım

Deneyi farklı bir modelle (yerel ve ticari) tekrarlayın; farkları tabloya ekleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
