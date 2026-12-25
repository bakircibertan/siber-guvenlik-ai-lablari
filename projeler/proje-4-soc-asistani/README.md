# Proje 4: ML + LLM Destekli SOC Asistanı

**Kısım IV bitirme projesi** (Bölüm 38-46) · Seviye: Orta · Süre: 30-40 saat

## Senaryo
Küçük bir SOC ekibi her sabah yüzlerce alarm ve binlerce log satırıyla boğuşuyor. Onlara, logları okuyup **kural tabanlı** ve **makine öğrenmesi tabanlı** tespitleri birleştiren, sonuçları bir LLM ile **kanıta dayalı** biçimde özetleyen ve ne kadar iyi çalıştığını **ölçen** bir komut satırı aracı yazacaksınız.

## Mimari
```
auth.log, nginx access.log, Zeek conn.log (Proje 2)
        │
   [ayrıştırıcılar] ──> olay tablosu (pandas)
        │
   ┌────┴──────────────┬──────────────────────┐
[kurallar]        [ML: Isolation Forest]   [işaret analizi]
(Bölüm 34, 39)    (Bölüm 42)               (Bölüm 25)
   └────┬──────────────┴──────────────────────┘
        │  alarmlar (kanıt kimlikleriyle)
   [LLM özetleyici] ── ortak/llm.py, <kayit> sınırlayıcıları
        │
   [doğrulayıcı] ── pydantic şema + kanıt kimliği kontrolü
        │
   rapor.md / alarmlar.jsonl
```

## Görevler
1. `soc_asistani/` paketi: `ayristir.py`, `kurallar.py`, `ml.py`, `ozetle.py`, `cli.py` (`python -m soc_asistani analiz LOG...`).
2. **Etiketli değerlendirme seti:** Proje 2 ve Bölüm 34 laboratuvarlarından en az 500 olay; içine bildiğiniz saldırıları (kaba kuvvet, püskürtme, dizin tarama, işaret) yerleştirin; `etiketler.csv`.
3. **Ölçüm:** Her dedektör ve birleşik sistem için kesinlik, duyarlılık, PR-AUC; eşik seçimi gerekçesi. Bir "çoğunluk sınıfı" tabanıyla karşılaştırın.
4. **LLM katmanı:** Sıcaklık 0; her iddia kanıt kimliğine bağlı; doğrulamadan geçemeyen özet analiste "doğrulanamadı" olarak gider. Log alanlarına gömülmüş 10 prompt injection denemesiyle test edin (Bölüm 50'ye hazırlık).
5. **Mühendislik:** pytest (en az 15 test), ruff, CI; `LLM_ARKA_UC=sahte` ile çevrimdışı çalışabilmeli.
6. **Model kartı** (`MODEL-KARTI.md`): amaç, veri, metrikler, bilinen sınırlamalar, kötüye kullanım ve kaçınma riskleri.

## Puanlama (100)
| Ölçüt | Puan | "Mükemmel" ne demek? |
|---|---|---|
| Ayrıştırma ve kurallar | 15 | Bozuk satırlara dayanıklı; kurallar test edilmiş |
| ML bileşeni | 20 | Özellikler gerekçeli; veri sızıntısı yok; taban modelle karşılaştırılmış |
| Değerlendirme | 25 | Etiketli set, doğru metrikler, eşik analizi, hata incelemesi (hangi saldırılar kaçtı, neden?) |
| LLM katmanı | 20 | Kanıta bağlı, doğrulanmış çıktı; injection testleri ve sonuçları |
| Mühendislik ve belgeler | 20 | Testler + CI yeşil; README'den 5 dakikada çalıştırılabiliyor; model kartı dürüst |
