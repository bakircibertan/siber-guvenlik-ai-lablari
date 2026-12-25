# Bulgu: <kısa, etkiyi anlatan başlık>

| Alan | Değer |
|---|---|
| Kimlik | BULGU-001 |
| Önem | Kritik / Yüksek / Orta / Düşük / Bilgi |
| CVSS 4.0 | AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N (puan) |
| CWE | CWE-89: SQL Injection |
| Etkilenen varlık | `http://127.0.0.1:5029/ara` (laboratuvar) |
| Durum | Açık / Düzeltildi / Doğrulandı |

## Özet
Teknik olmayan bir yöneticinin anlayacağı 2-3 cümle: ne var, ne olabilir?

## Ayrıntı
Zafiyetin teknik açıklaması ve kök neden (hangi kod/yapılandırma, neden).

## Yeniden üretme adımları
1. ...
2. ...

```http
GET /ara?kategori=kitap'%20OR%20'1'='1'%20-- HTTP/1.1
Host: 127.0.0.1:5029
```

## Kanıt
Ekran görüntüsü veya kısaltılmış istek/yanıt. Gizli veriyi maskeleyin.

## Etki
Gizlilik / bütünlük / erişilebilirlik açısından en kötü gerçekçi senaryo.

## Öneri
- **Kısa vade:** ...
- **Kalıcı çözüm:** (örn. parametreli sorgu; kod örneği)
- **Tespit:** Bu saldırıyı loglarda nasıl görürsünüz?

## Doğrulama
Düzeltmeden sonra aynı adımlar uygulandığında ne oldu? (test adı: `test_b29_web.py::test_sqli`)

## Kaynaklar
- OWASP, CWE, ilgili kitap bölümü
