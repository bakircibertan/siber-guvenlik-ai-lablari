# Tehdit Modeli — <Sistem adı>

**Sürüm / tarih:** · **Katılımcılar:** · **Yöntem:** STRIDE (+ yapay zekâ bileşenleri için OWASP LLM/Agentic Top 10 ve MITRE ATLAS)

## 1. Sistem tanımı
Ne yapıyor, kimler kullanıyor, hangi veriler işleniyor?

## 2. Veri akış diyagramı
Bileşenler, veri akışları ve **güven sınırları** (kullanıcı ↔ uygulama, uygulama ↔ LLM, LLM ↔ araçlar, RAG deposu, dış içerik).

```
[Kullanıcı] --(istem)--> [Uygulama] --(bağlam)--> [LLM]
                              |                     |
                        [RAG deposu]          [Araçlar / MCP]
  -- güven sınırı --  [Dış içerik: e-posta, web, belgeler]
```

## 3. Varlıklar
| Varlık | Neden değerli? | Sahibi |
|---|---|---|

## 4. Tehditler
| # | Bileşen / akış | STRIDE | Tehdit | OWASP / ATLAS | Olasılık (1-5) | Etki (1-5) | Risk |
|---|---|---|---|---|---|---|---|
| T1 | Dış içerik → LLM | Tampering | Dolaylı prompt injection ile araç kötüye kullanımı | LLM01 / AML.T0051 | 4 | 4 | 16 |

## 5. Kontroller
| Tehdit | Önleyici kontrol | Tespit edici kontrol | Kalan risk |
|---|---|---|---|

## 6. Ölümcül üçlü kontrolü
Sistem aynı anda (a) özel verilere erişiyor, (b) güvenilmeyen içerik işliyor ve (c) dışarıya iletişim kurabiliyor mu? Evet ise hangi bacak kesildi?

## 7. Varsayımlar ve kapsam dışı
