rule Ornek_Fidye_Notu
{
    meta:
        aciklama = "Eğitim amaçlı örnek: fidye notu içeren dosyalar (Bölüm 33)"
        yazar = "Kitap okuyucusu"
    strings:
        $not1 = "dosyalariniz sifrelendi" nocase ascii wide
        $not2 = "bitcoin" nocase
        $uzanti = ".kilitli" ascii
    condition:
        filesize < 2MB and ($not1 or ($not2 and $uzanti))
}
