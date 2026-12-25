# Laboratuvar Ortamı

| Makine | IP (host-only) | Rol | İlk kullanıldığı bölüm |
|---|---|---|---|
| `atolye` | 192.168.56.100 | Çalışma masaüstü: araçlar, Python, Wireshark | 2 |
| `sunucu` | 192.168.56.101 | Hedef/sunucu: SSH, nginx, auditd | 2, 11 |
| `gecit` | 192.168.56.2 / 192.168.57.1 | Yönlendirici ve güvenlik duvarı (isteğe bağlı) | 16, 24 |
| `istemci` | 192.168.57.x | İkinci ağdaki istemci (Bölüm 24'te elle eklenir) | 24 |
| Kali | 192.168.56.10 | Sızma testi makinesi (elle kurulur) | 31 |
| Metasploitable 2 | 192.168.56.20 | Kasıtlı zafiyetli hedef; **yalnızca host-only veya Internal Network** | 31 |

Elle kurulumda VirtualBox DHCP'si farklı adresler verebilir; kendi adreslerinizi `ip a` ile bulun ve komutlardaki IP'leri buna göre değiştirin. `192.168.56.1` ana makinenin (host) adresidir.

## Seçenek 1: Elle kurulum (önerilen ilk yol)
Bölüm 2'deki adımlarla VirtualBox'ta Ubuntu 24.04 kurun. Kurulumu bir kez elle yapmak, Linux'u tanımanın en iyi yoludur.

## Seçenek 2: Vagrant
```bash
cd ortam
vagrant up atolye sunucu          # gecit yalnızca gerektiğinde: vagrant up gecit
vagrant snapshot save temiz       # bir şeyleri bozmadan önce mutlaka
vagrant ssh atolye
```

## Web laboratuvarları (Bölüm 29-31)
Docker kurulumu Bölüm 8'dedir.
```bash
docker compose -f ortam/docker-compose.web.yml up -d
# DVWA: http://127.0.0.1:8081   Juice Shop: http://127.0.0.1:3000
docker compose -f ortam/docker-compose.web.yml down
```
Kitabın kendi zafiyetli uygulaması: `python labs/bolum-29/zafiyetli_uygulama.py` (yalnızca 127.0.0.1:5029).

## Python ortamı (Kısım IV-V)
```bash
python3 -m venv .venv && source .venv/bin/activate
make kur                 # requirements.txt
pip install -r requirements-ek.txt   # isteğe bağlı: torch, mcp, yara-python, ...
make test
```

## LLM arka ucu
| `LLM_ARKA_UC` | Gereksinim | Ne zaman? |
|---|---|---|
| `sahte` (varsayılan) | Yok | Testler, CI, kodu anlamak |
| `ollama` | `ollama pull qwen3:8b`, servis 127.0.0.1:11434 | Gerçek ölçümler, ücretsiz, veriniz makinenizde kalır |
| `anthropic` | `ANTHROPIC_API_KEY` ortam değişkeni | Ticari modelle karşılaştırma |

API anahtarlarını asla depoya koymayın; `.env` dosyası `.gitignore`'dadır ve CI'da gitleaks çalışır.

## Güvenlik kuralları
- Zafiyetli uygulamaları yalnızca `127.0.0.1` veya host-only ağda çalıştırın.
- Gerçek zararlı yazılım örneklerini depoya koymayın (`ornekler/zararli/` yok sayılır).
- Kablosuz laboratuvarı (Bölüm 22) yalnızca size ait erişim noktasında yapın.
