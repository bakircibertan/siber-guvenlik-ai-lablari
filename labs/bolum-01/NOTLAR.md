 ****adım-1****
 
 200(10'luk)=11001000(2'lik)
 
 11110000(2'lik)=240(10'luk)
 
 255(10'luk)=FF(16'lık)
 
 ****adım-2****
 
 tabanlar.py çıktısı
 
 ondalık      ikili onaltılık
      0          0         0
      1          1         1
      7        111         7
      8       1000         8
     15       1111         f
     16      10000        10
    127    1111111        7f
    128   10000000        80
    192   11000000        c0
    255   11111111        ff
192.168.1.1 = 11000000.10101000.00000001.00000001
'Güvenlik ş' bayt uzunlukları: {'utf-8': 12, 'utf-16': 20, 'latin-1': 10}

192.168.1.1 --> IPv4 32 bit adreslenebilir rahat okunması acısından 8 er bitlik 4 gruba ayrılmış  ve her 8 bit ondalık gösterimle ifade edilmiş bir standart  192.168.1.1 = 11000000.10101000.00000001.00000001

 ****adım-3****
bazı alfabelerdeki harfler 1 byte değildir örneğin türkçe karakterlerde ş ç ü gibi harfler 2 byte bu yüzden  'Güvenlik ş' bayt uzunlukları: {'utf-8': 12, 'utf-16': 20, 'latin-1': 10} bu tür kodlamalarda farklı byte uzunlukları olabilir.

 ****adım-4****
 sihirli byte'lar zararlı yazılım kontrolünde onemli bir yere sahiptir.örneğin saldırgan bir zararlı calıstırılabilir dosyanın adını normal bir pdf dosyası gibi değiştirip  onu çalıstırmamızı sağlayabilir 
 sihirli byte kontrolü dosyanın içindeki ilk bytlara bakarak dosyanın ne olduğunu bulabilir bu da güvenlik için onemlidir   
 
****adım-5****
lscpu , free -h, lspci gibi komutlarla sistem bilginize bakabilirsiniz. 
