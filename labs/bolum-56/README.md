# Bölüm 56: Yapay Zekâ Yönetişimi, Standartlar ve Mevzuat

> Kısım V (Yapay Zekâ Güvenliği) · Seviye: **Orta-üst** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 56

## Hedef

Bu dizin, kitabın 56. bölümündeki laboratuvar çalışmalarının (Laboratuvar 56.1: Hayali bir şirket için AI yönetişim paketi) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. LLM gerektiren adımlar için `LLM_ARKA_UC=ollama` (yerel) veya `anthropic`; varsayılan `sahte` arka uç API anahtarı olmadan çalışır.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `yonetisim/ai-envanteri.csv` | Veri / şablon tablosu |
| `yonetisim/kabul-edilebilir-kullanim.md` | Yapay Zekâ Kabul Edilebilir Kullanım Politikası (taslak) |
| `yonetisim/olay-mudahale-eki.md` | AI Olay Müdahale Eki (PICERL) |
| `yonetisim/risk-kaydi.csv` | Veri / şablon tablosu |
| `yonetisim/yukumluluk-haritasi.md` | Yükümlülük Haritası (ön değerlendirme — hukuki görüş değildir) |

## Adımlar

**Laboratuvar 56.1: Hayali bir şirket için AI yönetişim paketi**

Orta ölçekli, hayali bir Türk e-ticaret şirketi tasarlayın. Şirket; bir müşteri destek asistanı (RAG ve sipariş sorgulama aracıyla), ürün açıklamaları üreten bir içerik aracı ve geliştiriciler için bir kodlama ajanı kullanıyor olsun; ayrıca AB'deki müşterilere de satış yapsın. Bu şirket için:

1. Üç sistemi içeren, bu bölümdeki alanları kapsayan bir **AI envanteri** hazırlayın.
2. En az 15 riskli bir **AI risk kaydı** hazırlayın; her risk için OWASP ve ATLAS eşlemelerini, olasılık/etki puanlarını, kontrolleri ve risk işleme kararını yazın.
3. İki sayfalık bir **AI kabul edilebilir kullanım politikası** yazın.
4. Bölümdeki altı senaryodan en az üçünü kapsayan bir **AI olay müdahale planı eki** hazırlayın (Bölüm 35'teki PICERL yapısıyla).
5. KVKK, 7545 sayılı Kanun ve AB Yapay Zekâ Yasası açısından bir **yükümlülük haritası** çıkarın: Her sistem hangi düzenlemelerin hangi hükümlerine tabi olabilir? (Hukuki danışmanlık yerine geçmeyen bir ön değerlendirme olarak.)
6. Bölüm 54'teki red team raporunuzu NIST AI RMF'nin dört işlevine göre yeniden düzenleyin.

Bu paket, teknik bilginizi kurumsal dile çevirebildiğinizin kanıtı olacaktır ve iş görüşmelerinde gösterebileceğiniz güçlü bir portföy çalışmasıdır (Ek B).

## Teslim

`labs/bolum-56/` dizinine yönetişim paketinizi (envanter, risk kaydı, politika, olay müdahale eki, yükümlülük haritası) ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Sonuçları tekrar sayısı ve güven aralığıyla raporladınız (tek bir deneme kanıt değildir).
- [ ] Her savunmanın neyi durdurduğunu ve neyi durdurmadığını ölçümle gösterdiniz.
- [ ] Depoya zararlı yük, çalışan jailbreak istemi veya gizli anahtar koymadınız.

## İleri adım

Deneyi farklı bir modelle (yerel ve ticari) tekrarlayın; farkları tabloya ekleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
