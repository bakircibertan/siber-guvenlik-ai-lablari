# Bu Depoyu Portföye Dönüştürmek

Bir işe alım yöneticisi deponuza **en fazla 2-3 dakika** bakar. Bu sürede şunu görmeli: *temelden başlayıp ölçülebilir işler üretmiş biri.*

## 1. Kendi deponuzu oluşturun
```bash
git clone <bu-deponun-adresi> siber-guvenlik-ai-lablari && cd siber-guvenlik-ai-lablari
rm -rf .git && git init -b main
git add . && git commit -m "Başlangıç: kitap laboratuvar iskeleti"
gh repo create siber-guvenlik-ai-lablari --public --source . --push   # veya GitHub web arayüzü
```
`LICENSE` dosyasındaki `<Adınız Soyadınız>` alanını kendi adınızla değiştirin.

## 2. Her laboratuvardan sonra
- `labs/bolum-NN/NOTLAR.md` dosyasını doldurun (`sablonlar/laboratuvar-defteri.md`).
- Küçük ve anlamlı commit'ler: `git commit -m "bolum-34: parola püskürtme tespiti ve testleri"`.
- Ana README'deki tabloda durum sütununu güncelleyin (⬜ → ✅).

## 3. Vitrin
Ana README'nin en üstüne kendi "öne çıkanlar" bölümünüzü yazın:
- En iyi 3 projenizin tek cümlelik özeti ve bağlantısı
- Bir ölçüm sonucu (ör. "Politika katmanı, dolaylı injection ile dışarı veri gönderimini %58'den %0'a [GA: 0-%7] indirdi")
- Bir görsel (mimari diyagram veya sonuç grafiği)

## 4. Dışarıya açılın
- Her bitirme projesi için bir blog yazısı (ne denedim, ne öğrendim, ne işe yaramadı).
- CTF yazıları (yalnızca yarışma bittikten sonra ve kurallar izin veriyorsa).
- Açık kaynak katkı: kullandığınız bir aracın belgelerinde Türkçe çeviri, bir hata düzeltmesi, bir Sigma kuralı.

## 5. Kontrol listesi (paylaşmadan önce)
- [ ] `gitleaks detect` temiz; `.env` yok
- [ ] Zafiyetli uygulamaların README'sinde "yalnızca yerel" uyarısı var
- [ ] Çıktılarda gerçek IP/MAC/SSID/kişi adı yok
- [ ] CI rozeti yeşil
- [ ] `LICENSE` kendi adınızla
