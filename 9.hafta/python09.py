# 9. HAFTA - DOSYA İŞLEMLERİ (FILE HANDLING)

# BÖLÜM 1 - GEÇİCİ VE KALICI VERİ SAKLAMA

# Şimdiye kadar oluşturduğumuz programlarda veriler programın çalışma belleğinde (RAM) tutuluyordu.
# RAM (Random Access Memory): Programların çalışırken kullandığı geçici bellektir.
# STACK: Fonksiyon çağrılarının ve çalışma bağlamlarının yönetilmesinde kullanılan bellek yapısıdır.
# HEAP: Python nesnelerinin dinamik olarak yönetildiği bellek alanıdır. Listeler, sözlükler ve stringler bu alanda yönetilir.
# Stack ve Heap bellek yönetimiyle ilgilidir. Her ikisi de kalıcı veri saklama yöntemi değildir.
# SSD / HDD: Dosyaların kalıcı olarak saklandığı depolama birimleridir.


# BÖLÜM 2 - DOSYA AÇMA VE KAPATMA

# open() : Bir dosyayı açmak veya oluşturmak için kullanılır.
# close(): Açılan dosyayı kapatmak için kullanılır.

# Genel kullanım:

# dosya = open("dosya_adi.txt", "mod", encoding="utf-8")

# 1. parametre: Dosyanın adı veya yolu
# 2. parametre: Dosyanın hangi modda açılacağı
# 3. parametre: Karakter kodlaması

# encoding="utf-8" Türkçe karakterlerin doğru şekilde okunmasını ve yazılmasını sağlar.


# DOSYA ERİŞİM MODLARI (FILE MODES)

# r  : Read - Dosyayı okumak için açar.
#      Dosya yoksa hata verir.

# w  : Write - Dosyayı yazmak için açar.
#      Dosya yoksa oluşturur.
#      Dosya varsa önceki içeriğini siler.

# a  : Append - Dosyanın sonuna veri ekler.
#      Dosya yoksa oluşturur.
#      Mevcut içeriği silmez.

# x  : Exclusive Creation - Yeni dosya oluşturur.
#      Dosya zaten varsa hata verir.

# r+ : Hem okuma hem yazma işlemi yapar.
#      Dosya mevcut olmalıdır.
#      Dosyanın içeriğini açılışta silmez.

# w+ : Hem yazma hem okuma işlemi yapar.
#      Dosya varsa içeriğini siler.

# a+ : Hem ekleme hem okuma işlemi yapar.
#      Yazma işlemleri dosyanın sonuna yapılır.


# BÖLÜM 3 - DOSYAYA YAZMA (WRITE)

# w modu ile dosya oluşturabilir ve veri yazabiliriz.

dosya = open("ogrenciler.txt", "w", encoding="utf-8")

dosya.write("Ali")

dosya.close()

# write() metodu dosyaya string türünde veri yazar.
# close() dosyayı kapatır ve bekleyen yazma verilerinin işletim sistemine aktarılmasını sağlar.

# ÖRNEK - Birden fazla veri yazma

dosya = open("ogrenciler.txt", "w", encoding="utf-8")

dosya.write("Ali")
dosya.write("Ayşe")
dosya.write("Mehmet")

dosya.close()

# ÖRNEK - Alt satıra geçme

dosya = open("ogrenciler.txt", "w", encoding="utf-8")

dosya.write("Ali\n")
dosya.write("Ayşe\n")
dosya.write("Mehmet\n")

dosya.close()

# ÖRNEK - w modunun mevcut verilere etkisi

dosya = open("ogrenciler.txt", "w", encoding="utf-8")

dosya.write("Zeynep\n")

dosya.close()

# w modu dosyanın mevcut içeriğini açıldığı anda siler. write() çağrılmasa bile eski içerik kaybolur.


# BÖLÜM 4 - DOSYAYA VERİ EKLEME (APPEND)

# Mevcut verileri silmeden yeni veri eklemek için a (append) modu kullanılır.

dosya = open("ogrenciler.txt", "a", encoding="utf-8")

dosya.write("Ahmet\n")
dosya.write("Elif\n")

dosya.close()

# ÖRNEK - Kullanıcıdan alınan veriyi dosyaya kaydetme

isim = input("Öğrenci adını giriniz: ")

dosya = open("ogrenciler.txt", "a", encoding="utf-8")

dosya.write(isim + "\n")

dosya.close()

print("Öğrenci başarıyla kaydedildi.")

# Program her çalıştırıldığında yeni öğrenci bilgisi mevcut kayıtların sonuna eklenir.
# Program kapatılsa bile kayıtlar dosyada korunur.


# BÖLÜM 5 - DOSYADAN VERİ OKUMA (READ)

dosya = open("ogrenciler.txt", "w", encoding="utf-8")

dosya.write("Ali\n")
dosya.write("Ayşe\n")
dosya.write("Mehmet\n")
dosya.write("Zeynep\n")

dosya.close()


# Python'da dosya okumak için üç temel metot vardır:

# read()      : Kalan içeriği tek bir string olarak okur.
# readline()  : Bir satır okur.
# readlines() : Kalan satırları liste olarak döndürür.


# read() METODU

dosya = open("ogrenciler.txt", "r", encoding="utf-8")

icerik = dosya.read()

print(icerik)
print(type(icerik))

dosya.close()


# readline() METODU

dosya = open("ogrenciler.txt", "r", encoding="utf-8")

satir1 = dosya.readline()
satir2 = dosya.readline() # Her readline() çağrısı sıradaki satırı okur.

print(satir1)
print(satir2)

dosya.close()


dosya = open("ogrenciler.txt", "r", encoding="utf-8")

print(dosya.readline(), end="") # end="" print() fonksiyonunun otomatik olarak yeni satıra geçmesini engeller.
print(dosya.readline(), end="")

dosya.close()


# readlines() METODU

dosya = open("ogrenciler.txt", "r", encoding="utf-8")

satirlar = dosya.readlines()

dosya.close()

print(satirlar) # Her satır listenin bir elemanı olur.
print(type(satirlar))

print(satirlar[0]) # Listenin ilk elemanına erişim.

print("Toplam öğrenci sayısı:", len(satirlar)) # Dosyadaki satır sayısını bulma.


# BÖLÜM 6 - DÖNGÜ KULLANARAK DOSYA OKUMA

dosya = open("ogrenciler.txt", "r", encoding="utf-8")

for satir in dosya:
    print(satir, end="")

dosya.close()

# Özellikle büyük dosyalarda satır satır okumak, bütün dosyayı belleğe almaktan daha verimli olabilir.

# ÖRNEK - Dosyadaki satır sayısını bulma

dosya = open("ogrenciler.txt", "r", encoding="utf-8")

sayac = 0

for satir in dosya:
    sayac += 1

dosya.close()

print("Toplam öğrenci sayısı:", sayac)

# ÖRNEK - Öğrencileri numaralandırarak listeleme

dosya = open("ogrenciler.txt", "r", encoding="utf-8")

sayac = 1

for satir in dosya:
    print(sayac, "-", satir, end="")
    sayac += 1

dosya.close()


# BÖLÜM 7 - writelines() METODU

# writelines() birden fazla string değerini dosyaya yazmak için kullanılabilir.

ogrenciler = ["Ali\n", "Ayşe\n", "Mehmet\n"]

dosya = open("ogrenciler.txt", "w", encoding="utf-8")

dosya.writelines(ogrenciler) # writelines() otomatik olarak yeni satır eklemez.

dosya.close()

# Alternatif yöntem: for döngüsü ve write()

ogrenciler = ["Ali", "Ayşe", "Mehmet"]

dosya = open("ogrenciler.txt", "w", encoding="utf-8")

for ogrenci in ogrenciler:
    dosya.write(ogrenci + "\n")

dosya.close()

# ÖRNEK - Sayısal verileri dosyaya yazma

notlar = [85, 90, 75, 60]

dosya = open("sayisal_notlar.txt", "w", encoding="utf-8")

for not_degeri in notlar:
    dosya.write(str(not_degeri) + "\n") # Metin modunda write() metodu string değer kabul eder. Bu nedenle int değerlerini str() ile dönüştürüyoruz.

dosya.close()


# BÖLÜM 8 - DOSYA OLUŞTURMA (x MODU)

# x modu yalnızca yeni bir dosya oluşturmak için kullanılır.
# Dosya zaten mevcutsa FileExistsError hatası oluşur.
# Aşağıdaki kodu ilk çalıştırmada dosya oluşur. İkinci çalıştırmada hata alınır. Tekrar çalıştırabilmek için önce yeni_dosya.txt dosyasını silmek gerekir.

# dosya = open("yeni_dosya.txt", "x", encoding="utf-8")
# dosya.write("Yeni dosya oluşturuldu.")
# dosya.close()


# BÖLÜM 9 - DOSYA İMLECİ (FILE POINTER)

# Dosya imleci, dosya içerisindeki mevcut okuma veya yazma konumunu temsil eder.

# tell(): İmlecinin mevcut dosya konumunu döndürür.
# seek(): Dosya imlecinin konumunu değiştirir.

dosya = open("ornek.txt", "w", encoding="utf-8")
dosya.write("Python Programlama")
dosya.close()

# ÖRNEK - Belirli sayıda karakter okuma

dosya = open("ornek.txt", "r", encoding="utf-8")
print(dosya.read(6))
print("Dosya imleci:", dosya.tell())
print(dosya.read())
dosya.close()

# read(6) en fazla 6 karakter okur. Sonraki read() kaldığı yerden okumaya devam eder.
# Metin modunda tell() sonucu her zaman karakter sayısına eşit olmak zorunda değildir.

# ÖRNEK - Dosyayı ikinci kez okuma

dosya = open("ornek.txt", "r", encoding="utf-8")

print("Birinci okuma:", dosya.read())
print("İkinci okuma:", dosya.read()) # İkinci read() boş string döndürür. Çünkü dosya imleci dosyanın sonundadır.
dosya.close()

# ÖRNEK - seek() ile başlangıca dönme

dosya = open("ornek.txt", "r", encoding="utf-8")
print(dosya.read())
dosya.seek(0) # seek(0) dosya imlecini dosyanın başlangıcına getirir.
print(dosya.read())
dosya.close()


# BÖLÜM 10 - HEM OKUMA HEM YAZMA (r+ MODU)

# r+ modu dosyayı hem okumak hem yazmak için açar. Dosyanın mevcut olması gerekir. Dosyanın içeriği açılırken silinmez.

dosya = open("ornek.txt", "r+", encoding="utf-8")
print(dosya.read())
dosya.write("\nDosya İşlemleri") # read() işleminden sonra imleç dosyanın sonundadır. Bu nedenle yeni veri dosyanın sonuna eklenir.
dosya.close()

# Mevcut verinin üzerine yazma

dosya = open("ornek.txt", "r+", encoding="utf-8")
dosya.write("Java")
dosya.close()

# r+ modunda yazma işlemi mevcut konumdan başlar. Java ifadesi ilk dört karakterin üzerine yazılmıştır.
# r+ modu her zaman dosyanın sonuna ekleme yapmaz. Bu nedenle dikkatli kullanılmalıdır.


# BÖLÜM 11 - with open() KULLANIMI

# with yapısı dosya yönetimini kolaylaştırır. with bloğu sona erdiğinde dosya otomatik olarak kapanır.
# Bu yapıya Context Manager (Bağlam Yöneticisi) denir.


# Klasik yöntem

dosya = open("ogrenciler.txt", "r", encoding="utf-8")
print(dosya.read())
dosya.close()

# with open() yöntemi

with open("ogrenciler.txt", "r", encoding="utf-8") as dosya: # as dosya ifadesi, açılan dosya nesnesine dosya ismiyle erişmemizi sağlar.
    print(dosya.read())

# Dosyanın kapalı olup olmadığını kontrol etme

with open("ogrenciler.txt", "r", encoding="utf-8") as dosya:
    print("Dosya kapalı mı?", dosya.closed)

print("Dosya kapalı mı?", dosya.closed)

# with open() ile dosyaya yazma

with open("ogrenciler.txt", "w", encoding="utf-8") as dosya:
    dosya.write("Ali\n")
    dosya.write("Ayşe\n")

# with open() ile dosyaya veri ekleme

with open("ogrenciler.txt", "a", encoding="utf-8") as dosya:
    dosya.write("Mehmet\n")


# BÖLÜM 12 - KARAKTER KODLAMASI (ENCODING)

# Bilgisayarlar karakterleri sayısal değerlerle temsil eder.
# UTF-8, Unicode karakterlerini temsil etmek için kullanılan yaygın bir karakter kodlamasıdır.
# Türkçe karakterlerin doğru şekilde saklanması ve okunması için encoding="utf-8" kullanabiliriz.

with open("turkce.txt", "w", encoding="utf-8") as dosya:
    dosya.write("İstanbul Kent Üniversitesi\n")
    dosya.write("Çığ, şeker, öğrenci, üzüm\n")


with open("turkce.txt", "r", encoding="utf-8") as dosya:
    print(dosya.read())


# BÖLÜM 13 - strip() METODU

# strip() bir string ifadenin başındaki ve sonundaki boşluk karakterlerini temizler.
# Normal boşluk, \n ve \t gibi karakterleri kaldırabilir. String ifadenin ortasındaki boşlukları kaldırmaz.

metin = "   Python Programlama   "

print(metin)
print(metin.strip())

# Dosyadan okunan satırları temizleme

with open("ogrenciler.txt", "r", encoding="utf-8") as dosya:
    for satir in dosya:
        print(satir.strip())

# Dosyadaki verileri temiz bir listeye aktarma

ogrenciler = []

with open("ogrenciler.txt", "r", encoding="utf-8") as dosya:
    for satir in dosya:
        ogrenciler.append(satir.strip())

print(ogrenciler)


# BÖLÜM 14 - split() METODU

# split() bir string ifadeyi belirli bir ayırıcıya göre parçalara ayırır ve liste döndürür.

metin = "Ali,85"

bilgiler = metin.split(",")

print(bilgiler)
print(bilgiler[0])
print(bilgiler[1])

# split() sonucundaki bütün elemanlar string türündedir.


# Dosyadan birden fazla bilgi okuma

with open("notlar.txt", "w", encoding="utf-8") as dosya:
    dosya.write("Ali,85\n")
    dosya.write("Ayşe,90\n")
    dosya.write("Mehmet,45\n")
    dosya.write("Zeynep,75\n")


# Dosyadaki her satırda öğrenci adı ve notu bulunuyor. Virgül karakterini ayırıcı olarak kullanacağız.

with open("notlar.txt", "r", encoding="utf-8") as dosya:
    for satir in dosya:
        bilgiler = satir.strip().split(",")
        print(bilgiler)


# Öğrenci adı ve notunu ayrı değişkenlere aktarma

with open("notlar.txt", "r", encoding="utf-8") as dosya:
    for satir in dosya:
        bilgiler = satir.strip().split(",")

        isim = bilgiler[0]
        not_degeri = int(bilgiler[1]) # Dosyadan okunan veriler string türündedir. Matematiksel işlem yapabilmek için not değerini int() ile tam sayıya dönüştürüyoruz.

        print("Öğrenci:", isim)
        print("Not:", not_degeri)
        print("-------------------")


# BÖLÜM 15 - DOSYA İŞLEMLERİNDE KARŞILAŞILAN HATALAR

# 1. FileNotFoundError - Mevcut olmayan bir dosyayı r modunda açmaya çalışmak.
# 2. FileExistsError - Mevcut bir dosyayı x modunda açmaya çalışmak.
# 3. UnsupportedOperation - Okuma modunda açılan dosyaya veri yazmaya çalışmak.
# 4. ValueError - Kapatılmış dosya üzerinde işlem yapmaya çalışmak.
# 5. TypeError - Metin dosyasına doğrudan sayısal veri yazmak.
# 6. PermissionError - Dosyayı okumak veya yazmak için gerekli erişim iznine sahip olmadığımızda oluşabilir.

