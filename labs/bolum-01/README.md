# Bölüm 1: Bir Bilgisayar Nasıl Çalışır?

> Kısım I (Linux) · Seviye: **Temel** · Kitap: *Yapay Zekâ Çağında Siber Güvenlik*, Bölüm 1

## Hedef

Bu dizin, kitabın 1. bölümündeki laboratuvar çalışmalarının (Laboratuvar 1.1: Bitlerden dosyalara) kodunu, kanıtlarını ve notlarını içerir. Laboratuvarı bitirdiğinizde bölümün "Bu bölümde öğrenecekleriniz" kutusundaki becerileri kendi ortamınızda uygulamış olacaksınız.

## Ortam

`atolye` sanal makinesi (Ubuntu 24.04). Kurulum: `ortam/README.md` ve Bölüm 2.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `sihirli_baytlar.py` | Bölüm 1 ve 33: Dosya türünü uzantıdan değil, ilk baytlardan tanımak. |
| `tabanlar.py` | Bölüm 1: Sayı tabanları ve karakter kodlamaları. |
| `test_b01.py` | Otomatik testler (pytest) |

Testleri çalıştırmak için depo kökünden: `python -m pytest labs/bolum-01 -q`

## Adımlar

**Laboratuvar 1.1: Bitlerden dosyalara**

Bu laboratuvar için **kod yazmanız gerekmez**. Python ve betik yazmayı ileride öğreneceksiniz (Bash Bölüm 10'da, Python Bölüm 38'de). Burada depodaki hazır programları çalıştırıp çıktılarını yorumlayacaksınız. Linux ortamına da gerek yoktur; Python 3 kurulu herhangi bir bilgisayar yeterlidir.

**Hazırlık (Windows):** python.org'dan Python'u kurun; kurulumda **"Add python.exe to PATH"** kutusunu işaretleyin. Depodaki `labs/bolum-01` klasörünü açın, pencerenin üstündeki adres çubuğuna `cmd` yazıp Enter'a basın. Açılan siyah pencere bir **komut satırıdır** (Bölüm 3'te ayrıntısıyla öğreneceksiniz). Komutları oraya yazacaksınız.

1. **Elle dönüşüm:** Kâğıt kalemle 200'ü ikili tabana, `11110000`'ı onluk tabana, 255'i onaltılık tabana çevirin.
2. `python tabanlar.py` komutunu çalıştırın. Program, seçilmiş sayıları ondalık, ikili ve onaltılık olarak yan yana yazar. 1. adımdaki cevaplarınızı tabloyla karşılaştırın. Aynı çıktıda 192.168.1.1 adresinin dört baytının ikili hali de var; her baytın neden tam 8 bit olduğunu kendi cümlelerinizle yazın.
3. Aynı çıktıda "Güvenlik ş" metninin UTF-8, UTF-16 ve Latin-1 kodlamalarındaki bayt uzunlukları yer alır. Metin 10 karakter olduğu halde UTF-8'de neden 12 bayt tuttuğunu açıklayın. İpucu: "ü" ve "ş" harflerine bakın.
4. **Sihirli baytlar:** Klasöre bir PNG resmi ve bir PDF dosyası kopyalayın. `python sihirli_baytlar.py resim.png belge.pdf` komutunu çalıştırın; her dosyanın ilk 8 baytını ve gerçek türünü görürsünüz. Sonra `resim.png` dosyasının adını `resim.pdf` olarak değiştirip komutu yeniden çalıştırın. Program hâlâ "PNG resmi" der. Uzantının değiştiğini ama içeriğin değişmediğini, bunun Bölüm 33'teki zararlı yazılım analizinde neden önemli olduğunu not edin.
5. Bilgisayarınızın CPU çekirdek sayısını, RAM miktarını ve disk türünü (SSD/HDD) bulun (Windows'ta Görev Yöneticisi > Performans). Bir sanal makineye ne kadar kaynak ayırabileceğinizi hesaplayın; Bölüm 2'de kullanacaksınız.

**İleri adım (Bölüm 38'den sonra):** Bu iki programı açıp okuyun ve kendiniz sıfırdan yazmayı deneyin. Bu bölüm o zaman size çok daha anlamlı gelecek.

## Teslim

`labs/bolum-01/` dizinine çalıştırdığınız komutları, çıktılarını ve 2-4. adımlardaki açıklamalarınızı içeren kısa bir `NOTLAR.md` dosyası ekleyin.

Notlarınızı bu dizinde `NOTLAR.md` olarak tutun (şablon: `sablonlar/laboratuvar-defteri.md`). IP, MAC, SSID ve kullanıcı adlarını paylaşmadan önce anonimleştirin.

## Değerlendirme ölçütleri

- [ ] Her adımı kendi makinenizde çalıştırdınız ve komutları/çıktıları `NOTLAR.md` dosyasına kaydettiniz.
- [ ] Her komutun ne yaptığını kendi cümlelerinizle bir satırda açıkladınız.
- [ ] Beklenmeyen bir çıktı veya hatayla karşılaştığınızda nedenini araştırıp not aldınız.

## İleri adım

Bölüm 38'de Python'u öğrendikten sonra `tabanlar.py` ve `sihirli_baytlar.py` programlarını kendiniz sıfırdan yazın.

---
Etik kural: Bu çalışmaları yalnızca size ait veya yazılı izniniz olan sistemlerde yapın. Bkz. [`ETIK.md`](../../ETIK.md).
