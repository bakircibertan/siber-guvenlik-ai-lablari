# Bölüm 11: SSH ve Uzaktan Yönetim

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 11

## Hedef

Bu dizin, kitabın 11. bölümündeki laboratuvar çalışmalarının (Laboratuvar 11.1: SSH'ı anahtarlarla ve sertleştirilmiş olarak kurmak) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Adımlar

**Laboratuvar 11.1: SSH'ı anahtarlarla ve sertleştirilmiş olarak kurmak**

1. `atolye` makinenizde `ssh-keygen -t ed25519 -C "lab"` ile parola korumalı bir anahtar çifti oluşturun ve `ssh-copy-id` ile sunucuya yükleyin.
2. Sunucunun anahtar parmak izini (`ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`) ilk bağlantıda gösterilenle karşılaştırın; `known_hosts` dosyasını inceleyin.
3. `~/.ssh/config` dosyasına sunucu için bir `Host lab-sunucu` girişi yazın.
4. Sunucuyu bu bölümdeki sertleştirme listesine göre yapılandırın: parola girişini ve root girişini kapatın, yalnızca belirli kullanıcılara izin verin; `sudo sshd -t` ile sözdizimini test edip servisi yeniden başlatın. **Önce ikinci bir oturumu açık tutun**: Kendinizi dışarıda bırakırsanız konsoldan düzeltebilmeniz gerekir.
5. `ssh -L 8080:localhost:80 lab-sunucu` ile yerel bir port yönlendirme tüneli kurun; sunucuda yalnızca `127.0.0.1`'e bağlı bir web sunucusuna (`python3 -m http.server 80 --bind 127.0.0.1`) tünel üzerinden erişin.
6. `sudo apt install fail2ban` ile kaba kuvvet korumasını kurun; `atolye` makinesinden yanlış kullanıcı adıyla birkaç kez bağlanmayı deneyip `sudo fail2ban-client status sshd` ile engellendiğinizi görün, sonra engeli kaldırın.
7. İleri adım: `ssh-audit` aracıyla sunucunuzun algoritma yapılandırmasını denetleyin ve önerileri uygulayın.

## Teslim

`labs/bolum-11/` dizinine `sshd_config` farklarınızı (`diff` çıktısı) ve ssh-audit önce/sonra raporlarını ekleyin. **Özel anahtarınızı asla depoya koymayın.**

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Aynı görevi bir Bash betiğine dönüştürün ve `shellcheck` ile denetleyin.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
