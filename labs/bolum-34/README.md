# Bölüm 34: SOC, SIEM, Log Analizi ve Tespit Mühendisliği

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 34

## Hedef

Bu dizin, kitabın 34. bölümündeki laboratuvar çalışmalarının (Laboratuvar 34.1: Python ile log analizi ve tespit) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `sigma/linux_ssh_kaba_kuvvet.yml` | Sigma kuralı: Linux SSH Başarısız Parola Denemesi |
| `sigma/office_supheli_alt_surec.yml` | Sigma kuralı: Office Uygulamasından Şüpheli Alt Süreç |
| `ssh_tespit.py` | Bölüm 34: Kayan pencereli SSH kaba kuvvet / parola püskürtme tespiti ve korelasyon. |
| `test_b34_ssh.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-34 -q`

## Adımlar

**Laboratuvar 34.1: Python ile log analizi ve tespit**

1. Bölüm 9'daki gibi bir `auth.log` dosyası kullanın veya kendi sanal makinenizde birkaç başarılı ve başarısız SSH girişi yaparak üretin. Bir saldırıyı taklit etmek için, kendi makinenize karşı yanlış parolalarla çok sayıda giriş deneyin.
2. Aşağıdaki betiği çalıştırın ve çıktısını yorumlayın:

```python
import re
from collections import defaultdict
from datetime import datetime

DESEN = re.compile(
    r"^(?P<zaman>\w{3}\s+\d+ \d\d:\d\d:\d\d) \S+ sshd\[\d+\]: "
    r"(?P<sonuc>Failed|Accepted) \S+ for (?:invalid user )?(?P<kullanici>\S+) "
    r"from (?P<ip>[\d.]+)"
)

basarisiz = defaultdict(list)            # ip -> [(zaman, kullanıcı)]
basarili = defaultdict(list)

with open("auth.log", encoding="utf-8", errors="replace") as f:
    for satir in f:
        m = DESEN.search(satir)
        if not m:
            continue
        # syslog satırlarında yıl yoktur; yılı biz ekliyoruz
        z = datetime.strptime(f"2026 {m['zaman']}", "%Y %b %d %H:%M:%S")
        hedef = basarisiz if m["sonuc"] == "Failed" else basarili
        hedef[m["ip"]].append((z, m["kullanici"]))

for ip, olaylar in basarisiz.items():
    kullanicilar = {k for _, k in olaylar}
    tur = "PAROLA PÜSKÜRTME?" if len(kullanicilar) >= 5 else "KABA KUVVET?"
    if len(olaylar) >= 10:
        print(f"[ALARM] {ip}: {len(olaylar)} başarısız deneme, "
              f"{len(kullanicilar)} farklı kullanıcı -> {tur}")
        if ip in basarili:                                  # korelasyon!
            print(f"   [KRİTİK] Aynı IP'den BAŞARILI giriş: {basarili[ip]}")
```

3. Betiği, yalnızca **son 10 dakika içindeki** denemeleri sayacak şekilde (kayan pencere) geliştirin. Eşik değerleri değiştirerek yanlış pozitif ve yanlış negatif dengesini gözlemleyin.
4. Aynı tespiti bir Sigma kuralı olarak yazın (`logsource: product: linux, service: sshd`).
5. İleri adım: **Wazuh**'u resmi belgelerindeki Docker kurulumuyla laboratuvarınıza kurun, Linux sanal makinenize ajan yükleyin ve kaba kuvvet denemelerinin panelde nasıl göründüğünü inceleyin.
6. İleri adım: Bir Windows laboratuvar makinesinde Sysmon kuruluyken, Atomic Red Team'den zararsız bir atom (örneğin T1053.005 zamanlanmış görev oluşturma) çalıştırın ve ilgili olayları bulun.

## Teslim

`labs/bolum-34/` dizinindeki kayan pencereli tespit betiğini, Sigma kurallarınızı ve testlerini tamamlayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-34`.

## İleri adım

Bölüm 38-39'da Python'u öğrendikten sonra bu laboratuvara dönün; hazır kodu kendiniz sıfırdan yazmayı deneyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
