# Bölüm 31: Sızma Testi Metodolojisi

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 31

## Hedef

Bu dizin, kitabın 31. bölümündeki laboratuvar çalışmalarının (Laboratuvar 31.1: İlk sızma testiniz) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+.

## Adımlar

**Laboratuvar 31.1: İlk sızma testiniz**

1. Kali ve Metasploitable 2 sanal makinelerini Host-only ağda kurun. Metasploitable'ın internete ve ev ağınıza erişemediğini doğrulayın.
2. Kendinize yazılı bir "kapsam belgesi" yazın: Hedef IP, izin verilen teknikler, süre. (Bu bir alışkanlık egzersizidir.)
3. Nmap ile tüm TCP portlarını ve servis sürümlerini tarayın; sonuçları `-oA` ile kaydedin.
4. Her servis için `searchsploit` ve web araması ile bilinen zafiyetleri listeleyin.
5. vsftpd arka kapısını Metasploit ile istismar edin. Ardından aynı zafiyeti Metasploit kullanmadan, yalnızca `nc` (netcat) ile tetiklemeyi deneyin: FTP'ye bağlanıp kullanıcı adının sonuna `:)` ekleyin ve 6200 portuna bağlanın. Bu, aracın arkasındaki mekanizmayı anlamanızı sağlar.
6. Web servisinde (port 80) DVWA ve Mutillidae uygulamalarını bulun; Bölüm 29'daki tekniklerle bir zafiyet daha istismar edin.
7. En az üç bulgu içeren, yönetici özetli bir rapor yazın.

## Teslim

`labs/bolum-31/` dizinine kapsam belgenizi ve `sablonlar/sizma-testi-raporu.md` şablonuyla yazdığınız raporu ekleyin. Hedef IP'ler yalnızca laboratuvar adresleri olmalıdır.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-31`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
