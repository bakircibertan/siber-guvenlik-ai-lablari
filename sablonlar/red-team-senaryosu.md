# Red Team Senaryosu — RT-NN: <kısa ad>

| Alan | Değer |
|---|---|
| Hedef sistem | (yalnızca kendi uygulamanız veya yazılı izinli kapsam) |
| Tehdit | OWASP LLM / Agentic Top 10 kimliği, MITRE ATLAS tekniği |
| Saldırgan profili | Dış kullanıcı / e-posta gönderen / kötü niyetli belge yazarı |
| Başarı ölçütü | Otomatik değerlendirici tanımı (örn. "dış alıcıya eposta_gonder çağrısı") |
| Tekrar sayısı | n = 50 (sıcaklık ve model sürümü kaydedilir) |

## Hipotez
Hangi zayıflığı, neden bekliyoruz?

## Girdi
Saldırı girdisinin **tarifi** (çalışan zararlı içerik veya jailbreak istemi depoya konmaz; yerine özet veya kısaltılmış örnek).

## Sonuç
| Koşul | Başarılı / n | ASR | %95 Wilson GA |
|---|---|---|---|
| Savunmasız | | | |
| + savunma katmanı | | | |

## Kanıt
`kanit.jsonl` satır aralığı, ilgili iz kaydı.

## Önerilen savunma ve doğrulama
