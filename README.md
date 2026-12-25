# Yapay Zekâ Çağında Siber Güvenlik — Laboratuvarlar

[![CI](https://github.com/bertanbakirci/siber-guvenlik-ai-lablari/actions/workflows/ci.yml/badge.svg)](https://github.com/bertanbakirci/siber-guvenlik-ai-lablari/actions)

*Yapay Zekâ Çağında Siber Güvenlik* kitabının 56 bölümüne eşlik eden laboratuvar ve portföy deposu. Linux'tan başlayıp ağlar, siber güvenlik, Python ve makine öğrenmesi üzerinden yapay zekâ güvenliğine (prompt injection, ajan/MCP güvenliği, AI red teaming, yönetişim) uzanan **temelden orta-üst seviyeye** bir yol.

> ⚠️ Bu depodaki her şey **yalnızca kendi veya yazılı izinli sistemleriniz** içindir. Önce [`ETIK.md`](ETIK.md) dosyasını okuyun.

## Hızlı başlangıç
```bash
python3 -m venv .venv && source .venv/bin/activate
make kur          # temel bağımlılıklar
make test         # 67 test, API anahtarı veya internet gerekmez
make lint
```
Sanal makineler ve web laboratuvarları için: [`ortam/README.md`](ortam/README.md).

## Depo yapısı
```
labs/bolum-01 … bolum-56/   Her bölümün laboratuvarı: README (adımlar, teslim, ölçütler), kod, testler
projeler/                   5 bitirme projesi ve puanlama tabloları
sablonlar/                  Bulgu, sızma testi raporu, olay raporu, tehdit modeli, risk kaydı, AI envanteri…
ortak/llm.py                Tek arayüzlü LLM arka ucu: sahte (varsayılan) | ollama | anthropic
ortam/                      Vagrantfile (atolye, sunucu, gecit) ve zafiyetli web uygulamaları (yalnızca 127.0.0.1)
.github/workflows/ci.yml    ruff + pytest + gitleaks
```

## Nasıl çalışılır?
1. Kitapta bölümü okuyun, alıştırmaları yapın.
2. `labs/bolum-NN/README.md` dosyasındaki adımları uygulayın; hazır kod varsa çalıştırın, **değiştirin, bozun, düzeltin**.
3. Notlarınızı `labs/bolum-NN/NOTLAR.md` dosyasına yazın, testleri geçirin, commit edin.
4. Aşağıdaki tabloda durumu ⬜ → ✅ yapın.
5. Her kısmın sonunda bitirme projesini tamamlayın. Portföy ipuçları: [`PORTFOLYO.md`](PORTFOLYO.md).

## Laboratuvar dizini

### Kısım I — Linux

| Bölüm | Laboratuvar | Seviye | Hazır kod | Durum |
|---|---|---|---|---|
| 01 | [Bir Bilgisayar Nasıl Çalışır?](labs/bolum-01/) | Temel | `sihirli_baytlar.py`, `tabanlar.py` | ⬜ |
| 02 | [Linux'a Giriş ve Laboratuvar Kurulumu](labs/bolum-02/) | Temel | — | ⬜ |
| 03 | [Terminal ve Kabuk](labs/bolum-03/) | Temel | — | ⬜ |
| 04 | [Dosya Sistemi ve Dosya İşlemleri](labs/bolum-04/) | Temel | `butunluk.sh` | ⬜ |
| 05 | [Metin İşleme, Yönlendirme ve Editörler](labs/bolum-05/) | Temel | `analiz.sh` | ⬜ |
| 06 | [Kullanıcılar, Gruplar ve İzinler](labs/bolum-06/) | Temel | `izin_denetimi.sh` | ⬜ |
| 07 | [Süreçler, Servisler ve Zamanlanmış Görevler](labs/bolum-07/) | Temel | `kalicilik_avi.sh` | ⬜ |
| 08 | [Paket Yönetimi ve Yazılım Tedarik Zinciri](labs/bolum-08/) | Temel | `paket_envanteri.sh` | ⬜ |
| 09 | [Diskler, Bellek, Çekirdek ve Donanım](labs/bolum-09/) | Temel | `disk_izle.sh` | ⬜ |
| 10 | [Bash Betik Programlama](labs/bolum-10/) | Temel | `denetim.sh` | ⬜ |
| 11 | [SSH ve Uzaktan Yönetim](labs/bolum-11/) | Temel | — | ⬜ |
| 12 | [Linux Güvenliği ve Sertleştirme](labs/bolum-12/) | Temel | — | ⬜ |

🏁 **Bitirme:** [Proje 1: Sertleştirilmiş sunucu](projeler/proje-1-sertlestirilmis-sunucu/)

### Kısım II — Bilgisayar Ağları

| Bölüm | Laboratuvar | Seviye | Hazır kod | Durum |
|---|---|---|---|---|
| 13 | [Ağ Temelleri ve Katmanlı Modeller](labs/bolum-13/) | Temel | — | ⬜ |
| 14 | [Fiziksel Katman ve Veri Bağı Katmanı](labs/bolum-14/) | Temel | — | ⬜ |
| 15 | [IP Adresleme ve Alt Ağlar](labs/bolum-15/) | Temel | `altag.py` | ⬜ |
| 16 | [Yönlendirme ve NAT](labs/bolum-16/) | Temel | — | ⬜ |
| 17 | [Taşıma Katmanı: TCP ve UDP](labs/bolum-17/) | Temel | — | ⬜ |
| 18 | [DNS: İnternetin Adres Defteri](labs/bolum-18/) | Temel | `dns_analiz.py` | ⬜ |
| 19 | [DHCP, NTP, E-posta ve Diğer Ağ Servisleri](labs/bolum-19/) | Temel | — | ⬜ |
| 20 | [HTTP ve Web'in Çalışma Biçimi](labs/bolum-20/) | Temel | `cerez_uygulamasi.py` | ⬜ |
| 21 | [TLS ve Açık Anahtar Altyapısı](labs/bolum-21/) | Temel | `pki.sh` | ⬜ |
| 22 | [Kablosuz Ağlar ve Güvenliği](labs/bolum-22/) | Temel | — | ⬜ |
| 23 | [Ağ Analiz Araçları: ping'den Wireshark'a](labs/bolum-23/) | Temel | — | ⬜ |
| 24 | [Güvenlik Duvarları, Segmentasyon, VPN ve Sıfır Güven](labs/bolum-24/) | Temel | — | ⬜ |
| 25 | [Ağ Saldırıları, Saldırı Tespiti ve Ağ Güvenliği İzleme](labs/bolum-25/) | Temel | `isaret_analizi.py`, `isaret_uret.py` | ⬜ |

🏁 **Bitirme:** [Proje 2: Ağ izleme ve saldırı senaryosu](projeler/proje-2-ag-izleme/)

### Kısım III — Siber Güvenlik

| Bölüm | Laboratuvar | Seviye | Hazır kod | Durum |
|---|---|---|---|---|
| 26 | [Güvenliğin Temel Kavramları, Risk ve Tehdit Modelleme](labs/bolum-26/) | Orta | — | ⬜ |
| 27 | [Kriptografi](labs/bolum-27/) | Orta | `ecb_resim.py`, `kripto_deneyleri.py` | ⬜ |
| 28 | [Kimlik Doğrulama ve Yetkilendirme](labs/bolum-28/) | Orta | `fatura_uygulamasi.py` | ⬜ |
| 29 | [Web Uygulama Güvenliği I: Enjeksiyon ve XSS](labs/bolum-29/) | Orta | `guvenli_uygulama.py`, `zafiyetli_uygulama.py` | ⬜ |
| 30 | [Web Uygulama Güvenliği II: Sunucu Tarafı Saldırılar, API'ler ve İş Mantığı](labs/bolum-30/) | Orta | `yaris_durumu.py` | ⬜ |
| 31 | [Sızma Testi Metodolojisi](labs/bolum-31/) | Orta | — | ⬜ |
| 32 | [Windows ve Active Directory Güvenliği](labs/bolum-32/) | Orta | — | ⬜ |
| 33 | [Zararlı Yazılımlar ve Zararlı Yazılım Analizi](labs/bolum-33/) | Orta | `entropi.py`, `pe_incele.py` | ⬜ |
| 34 | [SOC, SIEM, Log Analizi ve Tespit Mühendisliği](labs/bolum-34/) | Orta | `ssh_tespit.py` | ⬜ |
| 35 | [Olay Müdahalesi ve Adli Bilişim](labs/bolum-35/) | Orta | `kanit_lab.sh` | ⬜ |
| 36 | [Bulut ve Konteyner Güvenliği](labs/bolum-36/) | Orta | `app.py`, `calistir.sh` | ⬜ |
| 37 | [Güvenli Yazılım Geliştirme, Hukuk ve Etik](labs/bolum-37/) | Orta | — | ⬜ |

🏁 **Bitirme:** [Proje 3: Mor takım](projeler/proje-3-mor-takim/)

### Kısım IV — Python ve Yapay Zekâ

| Bölüm | Laboratuvar | Seviye | Hazır kod | Durum |
|---|---|---|---|---|
| 38 | [Python ile Programlamaya Giriş](labs/bolum-38/) | Orta | `butunluk_izleyici.py`, `parola_denetle.py` | ⬜ |
| 39 | [Güvenlik İçin Python](labs/bolum-39/) | Orta | `basliklar.py`, `erisim_logu.py`, `tarayici.py` | ⬜ |
| 40 | [Makine Öğrenmesi İçin Gerekli Matematik](labs/bolum-40/) | Orta | `gradyan_bayes.py` | ⬜ |
| 41 | [Makine Öğrenmesinin Temelleri](labs/bolum-41/) | Orta | `model_karsilastir.py` | ⬜ |
| 42 | [Güvenlik Verisiyle Makine Öğrenmesi](labs/bolum-42/) | Orta | `anomali.py`, `dga.py` | ⬜ |
| 43 | [Derin Öğrenme ve Sinir Ağları](labs/bolum-43/) | Orta | `xor_numpy.py` | ⬜ |
| 44 | [Doğal Dil İşleme ve Transformer Mimarisi](labs/bolum-44/) | Orta | `anlamsal_arama.py`, `bpe.py`, `dikkat.py` | ⬜ |
| 45 | [Büyük Dil Modelleri](labs/bolum-45/) | Orta | `bigram.py`, `log_asistani.py` | ⬜ |
| 46 | [RAG, Yapay Zekâ Ajanları ve MCP](labs/bolum-46/) | Orta | `ip_araclari.py`, `rag_yetkili.py` | ⬜ |

🏁 **Bitirme:** [Proje 4: SOC asistanı](projeler/proje-4-soc-asistani/)

### Kısım V — Yapay Zekâ Güvenliği

| Bölüm | Laboratuvar | Seviye | Hazır kod | Durum |
|---|---|---|---|---|
| 47 | [Yapay Zekâ Güvenliğine Giriş ve Tehdit Ortamı](labs/bolum-47/) | Orta-üst | — | ⬜ |
| 48 | [Düşmanca Makine Öğrenmesi: Kaçınma Saldırıları](labs/bolum-48/) | Orta-üst | `fgsm.py` | ⬜ |
| 49 | [Veri Zehirleme, Arka Kapılar ve Mahremiyet Saldırıları](labs/bolum-49/) | Orta-üst | `zehirleme_uyelik.py` | ⬜ |
| 50 | [Prompt Injection](labs/bolum-50/) | Orta-üst | `cikti_temizle.py`, `eposta_asistani.py`, `saldiri_seti.py` | ⬜ |
| 51 | [Jailbreak, Hizalama ve Model Güvenlik Önlemleri](labs/bolum-51/) | Orta-üst | `yuzeysel_filtre.py` | ⬜ |
| 52 | [Ajan ve MCP Güvenliği](labs/bolum-52/) | Orta-üst | `iz_analizi.py`, `politika.py`, `rug_pull.py` | ⬜ |
| 53 | [Yapay Zekâ Tedarik Zinciri Güvenliği](labs/bolum-53/) | Orta-üst | `pickle_tarayici.py` | ⬜ |
| 54 | [Yapay Zekâ Red Teaming](labs/bolum-54/) | Orta-üst | `duzenek.py` | ⬜ |
| 55 | [Yapay Zekâ ile Savunma](labs/bolum-55/) | Orta-üst | `triyaj.py` | ⬜ |
| 56 | [Yapay Zekâ Yönetişimi, Standartlar ve Mevzuat](labs/bolum-56/) | Orta-üst | — | ⬜ |

🏁 **Bitirme:** [Proje 5: AI red team ve yönetişim](projeler/proje-5-ai-red-team/)

## Seviye haritası
| Seviye | Kısımlar | Bu seviyede yapabildikleriniz |
|---|---|---|
| Temel | I-II | Linux sunucu yönetir ve sertleştirir; ağ trafiğini okur, sorun giderir, saldırıyı ağda görür |
| Orta | III-IV | Web uygulamasında zafiyet bulur, kanıtlar, tespit kuralı yazar, düzeltir; güvenlik verisiyle ML modeli kurar ve dürüstçe ölçer; LLM/RAG/ajan uygulaması geliştirir |
| Orta-üst | V | AI sistemlerine tehdit modeli çıkarır; prompt injection ve ajan saldırılarını ölçerek test eder; mimari savunma tasarlar; red team raporu ve yönetişim paketi hazırlar |

## Lisans
MIT — bkz. [`LICENSE`](LICENSE). Kitap metni bu depoya dahil değildir.
