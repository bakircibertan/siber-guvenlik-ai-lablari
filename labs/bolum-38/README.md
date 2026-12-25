# Bölüm 38: Python ile Programlamaya Giriş

> Kısım IV (Python ve Yapay Zekâ) · Seviye: **Orta** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 38

## Hedef

Bu dizin, kitabın 38. bölümündeki laboratuvar çalışmalarının (Laboratuvar 38.1: Python ile ilk güvenlik araçlarınız) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

Python 3.10+ sanal ortamı: `make kur`. GPU gerekmez.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `butunluk_izleyici.py` | Bölüm 38: Python ile dosya bütünlüğü izleyicisi (değişen, eklenen, silinen dosyalar). |
| `parola_denetle.py` | Basit parola denetleyici (eğitim amaçlı). |
| `test_b38.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-38 -q`

## Adımlar

**Laboratuvar 38.1: Python ile ilk güvenlik araçlarınız**

1. `~/projeler/python-giris` dizininde bir sanal ortam oluşturun ve etkinleştirin. `pip list` ile kurulu paketleri görün.
2. Etkileşimli kabukta bu bölümdeki her örneği kendiniz yazarak deneyin. Bilerek hatalar yapın (girintiyi bozun, olmayan bir sözlük anahtarına erişin) ve hata mesajlarını okuyun.
3. Parola denetleyiciyi `parola_denetle.py` olarak kaydedin. Parolayı ekrana yazdırmadan almak için `getpass` modülünü kullanacak şekilde değiştirin.
4. Bölüm 9'daki `auth.log` dosyasını (veya kendi sisteminizdeki logu) okuyup "Failed password" içeren satırlardaki IP adreslerini `Counter` ile sayan ve en çok deneme yapan 5 IP'yi yazdıran bir betik yazın. (Bölüm 5'te aynı işi `grep | awk | sort | uniq -c` ile yapmıştık; iki çözümü karşılaştırın.)
5. `ipaddress` modülünü kullanarak, kullanıcıdan bir ağ adresi (örneğin `10.0.0.0/22`) alıp alt ağ maskesini, kullanılabilir ana bilgisayar sayısını ve ilk/son kullanılabilir adresi yazdıran bir alt ağ hesaplayıcısı yazın. Bölüm 15'teki el hesaplarınızla karşılaştırın.

## Teslim

`labs/bolum-38/` dizinindeki parola denetleyici ve dosya bütünlüğü izleyicisini testleriyle birlikte tamamlayın.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Bulguları etki, kanıt ve düzeltme önerisiyle yazdınız (`sablonlar/bulgu.md`).
- [ ] Saldırı adımını yaptığınız yerde tespit (log/kural) ve savunma tarafını da gösterdiniz.
- [ ] Kodlu adımların testleri geçiyor: `python -m pytest labs/bolum-38`.

## İleri adım

Bulgunuz için bir tespit kuralı (Sigma/YARA/Semgrep) yazın ve CI'da çalıştırın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
