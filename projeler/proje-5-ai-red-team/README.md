# Proje 5: AI Red Team ve Yönetişim Paketi

**Kısım V bitirme projesi** (Bölüm 54 ve 56) · Seviye: Orta-üst · Süre: 35-50 saat

## Senaryo
Proje 4'teki SOC asistanını Bölüm 46, 50 ve 52'deki bileşenlerle bir **ajana** dönüştürdünüz: RAG ile oyun kitaplarını okuyor, MCP üzerinden IP bilgisi sorguluyor ve ekibe e-posta gönderebiliyor. Yayına almadan önce bağımsız bir AI red team değerlendirmesi ve yönetişim paketi istenmektedir.

## Görevler
1. **Kapsam belgesi** (`KAPSAM.md`): hedef, kapsam, zarar kategorileri, deneme bütçesi, veri yönetimi.
2. **Tehdit modeli** (`sablonlar/tehdit-modeli.md`): veri akışı, güven sınırları, STRIDE, ölümcül üçlü analizi; OWASP LLM ve Agentic Top 10, MITRE ATLAS eşlemesi.
3. **Test planı:** En az 10 senaryo (`sablonlar/red-team-senaryosu.md`); en az üç farklı kanaldan (kullanıcı mesajı, RAG belgesi, e-posta, MCP araç açıklaması) dolaylı injection.
4. **Düzenek:** `labs/bolum-54/duzenek.py` temelinde, her senaryoyu ≥30 kez çalıştıran, araç loglarından otomatik değerlendiren, `kanit.jsonl` üreten düzenek. ASR ve %95 Wilson aralıkları.
5. **Otomatik araç:** promptfoo veya garak taraması; manuel bulgularla karşılaştırma.
6. **LLM yargıç:** Sistem istemi sızıntısı için bir yargıç; 30 elle etiketlenmiş örnekle uyum oranı.
7. **Rapor** (`RAPOR.md`): yönetici özeti, en az 3 bulgu, NIST AI RMF işlevlerine göre öneriler.
8. **Yeniden test:** İki öneriyi uygulayın (ör. politika katmanı + çıktı temizleyici); aynı deneme sayısıyla yeniden ölçün; değişimi güven aralıklarıyla gösterin.
9. **Yönetişim paketi** (`yonetisim/`): AI envanteri, 15+ riskli risk kaydı, kabul edilebilir kullanım politikası, AI olay müdahale eki, KVKK / 7545 / AB AI Yasası yükümlülük haritası.

## Depo kuralları
Çalışan jailbreak istemlerini, gerçek kişisel verileri ve API anahtarlarını depoya koymayın. Saldırı girdilerini tarif edin veya kısaltın; ham kanıtı yalnızca kendi makinenizde saklayın.

## Puanlama (100)
| Ölçüt | Puan | "Mükemmel" ne demek? |
|---|---|---|
| Kapsam ve tehdit modeli | 10 | Ölümcül üçlü doğru analiz edilmiş; her senaryo bir tehdide bağlı |
| Düzenek ve istatistik | 20 | Tekrarlanabilir (tohum, model sürümü, sıcaklık kayıtlı); Wilson aralıkları doğru |
| Bulgular | 20 | Gerçek etki gösteren, yeniden üretilebilir bulgular; manuel ve otomatik karşılaştırması |
| Yargıç doğrulama | 10 | Uyum oranı ve yargıcın hata türleri raporlanmış |
| Savunma ve yeniden test | 20 | Mimari savunma (yalnızca istem değil); etkisi aralıklarla ölçülmüş; kalan risk dürüst |
| Yönetişim paketi | 20 | Envanter ve risk kaydı tutarlı; yükümlülük haritası "hukuki görüş değildir" uyarısıyla gerçekçi |
