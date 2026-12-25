# Bölüm 32: Windows ve Active Directory Güvenliği

> Kısım III (Siber Güvenlik) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 32

## Hedef

Bu dizin, kitabın 32. bölümündeki laboratuvar çalışmalarının (Laboratuvar 32.1: Kendi Active Directory laboratuvarınız) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` + `sunucu`; web laboratuvarları için Docker ve `ortam/docker-compose.web.yml` (yalnızca 127.0.0.1). Python 3.10+. Windows Server deneme sürümü + Windows istemci (değerlendirme lisansları) veya GOAD benzeri bir AD laboratuvarı.

## Adımlar

**Laboratuvar 32.1: Kendi Active Directory laboratuvarınız**

Bu laboratuvar daha fazla kaynak (en az 16 GB RAM önerilir) gerektirir; şimdi yapamıyorsanız daha sonra dönebilirsiniz.

1. Microsoft'un değerlendirme merkezinden (Evaluation Center) ücretsiz deneme sürümü **Windows Server** ve **Windows 10/11 Enterprise** imajlarını indirin. İkisini aynı Host-only ağda sanal makine olarak kurun.
2. Sunucuya "Active Directory Domain Services" rolünü ekleyip `lab.local` adında yeni bir orman oluşturun. İstemciyi etki alanına katın.
3. Birkaç kullanıcı, grup ve OU oluşturun. Bir kullanıcıya, bir OU üzerinde "parola sıfırlama" yetkisini devredin.
4. Bir etki alanı kullanıcısıyla oturum açıp PowerShell'de `whoami /all`, `net user /domain`, `net group "Domain Admins" /domain` komutlarını çalıştırın. Sıradan bir kullanıcının ne kadar bilgi görebildiğini not edin.
5. Olay Görüntüleyicisi'nde 4624 ve 4625 olaylarını bulun. Yanlış parolayla birkaç kez giriş yapmayı deneyip 4625 olaylarını inceleyin.
6. Sysmon'u bir topluluk yapılandırmasıyla (örneğin SwiftOnSecurity veya Olaf Hartong'un sysmon-modular yapılandırmaları) kurun ve süreç oluşturma olaylarını (Olay kimliği 1) inceleyin.
7. **PingCastle**'ı çalıştırıp raporu inceleyin. En yüksek riskli üç bulguyu düzeltin ve tekrar çalıştırın.
8. İleri adım: Kasıtlı olarak zafiyetli AD laboratuvarları sunan açık kaynak projeler (örneğin GOAD: Game of Active Directory) ve Hack The Box/TryHackMe'nin AD odaları, bu bölümdeki saldırı tekniklerini izinli ortamda pratik etmenizi sağlar.

## Teslim

`labs/bolum-32/` dizinine PingCastle önce/sonra puanlarınızı, düzelttiğiniz bulguları ve Sysmon yapılandırma notlarınızı ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-32`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
