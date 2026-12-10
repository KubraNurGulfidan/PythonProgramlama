# 10. HAFTA - ARAMA VE SIRALAMA ALGORİTMALARI
# SEARCHING AND SORTING ALGORITHMS


# BÖLÜM 1 - ARAMA VE SIRALAMA KAVRAMLARI

# SEARCHING (ARAMA):
# Bir veri topluluğu içerisinde belirli bir elemanın bulunup bulunmadığını veya konumunu belirleme işlemidir.

# Örnekler:
# - Öğrenci numarasına göre öğrenci bulma
# - Ürün koduna göre ürün arama
# - Telefon rehberinde kişi arama
# - Dosyada belirli bir kaydı bulma


# SORTING (SIRALAMA):
# Verilerin belirli bir kurala göre düzenlenmesidir.

# Örnekler:
# - Öğrenci notlarını büyükten küçüğe sıralama
# - Ürünleri fiyatlarına göre sıralama
# - İsimleri alfabetik olarak sıralama

# Ascending Order  : Artan sıralama
# Descending Order : Azalan sıralama


# BÖLÜM 2 - LINEAR SEARCH (DOĞRUSAL ARAMA)

# Linear Search, listedeki elemanları başlangıçtan itibaren sırayla kontrol eden arama algoritmasıdır.
# Listenin sıralı olması gerekmez.

# Algoritmanın adımları:

# 1. Listenin ilk elemanından başla.
# 2. Elemanı aranan değer ile karşılaştır.
# 3. Değerler eşitse aramayı sonlandır.
# 4. Eşit değilse sonraki elemana geç.
# 5. Listenin sonuna kadar devam et.


# ÖRNEK - Bir elemanın bulunup bulunmadığını kontrol etme

sayilar = [45, 12, 78, 23, 9, 56]
aranan = 23
bulundu = False

for sayi in sayilar:
    if sayi == aranan:
        bulundu = True
        break

if bulundu:
    print("Aranan değer bulundu.")
else:
    print("Aranan değer bulunamadı.")


# ÖRNEK - Aranan elemanın index değerini bulma

sayilar = [45, 12, 78, 23, 9, 56]
aranan = 23
index = -1 # -1 değerini elemanın bulunamadığını belirtmek için özel bir sonuç olarak kullanıyoruz.

for i in range(len(sayilar)):
    if sayilar[i] == aranan:
        index = i
        break

if index != -1:
    print("Aranan değer bulundu.")
    print("Index:", index)
else:
    print("Aranan değer bulunamadı.")


# ÖRNEK - Linear Search fonksiyonu

def linear_search(liste, aranan):
    for i in range(len(liste)):
        if liste[i] == aranan:
            return i # return çalıştığında fonksiyon sona erer. Bu nedenle ayrıca break kullanmamıza gerek yoktur.
    return -1

sayilar = [45, 12, 78, 23, 9, 56]
sonuc = linear_search(sayilar, 78)
print("Arama sonucu:", sonuc)

sonuc = linear_search(sayilar, 100)

print("Arama sonucu:", sonuc)


# ÖRNEK - Arama adımlarını görüntüleme

def linear_search_steps(liste, aranan):

    adim = 0

    for i in range(len(liste)):
        adim += 1
        print(f"Adım {adim}: {liste[i]} kontrol ediliyor.")

        if liste[i] == aranan:
            print("Toplam karşılaştırma:", adim)
            return i

    print("Toplam karşılaştırma:", adim)
    return -1


sayilar = [45, 12, 78, 23, 9, 56]

linear_search_steps(sayilar, 9)


# ÖRNEK - Tekrar eden bütün elemanları bulma

# Önceki algoritma ilk eşleşmeyi bulduğunda sona erer.
# Birden fazla eşleşme varsa ve hepsini bulmak istiyorsak aramaya devam etmemiz gerekir.

def find_all(liste, aranan):

    indexler = []

    for i in range(len(liste)):
        if liste[i] == aranan:
            indexler.append(i)
    return indexler

sayilar = [10, 20, 30, 20, 40, 20]

print(find_all(sayilar, 20))


# BÖLÜM 3 - BINARY SEARCH (İKİLİ ARAMA)

# Binary Search, arama alanını her adımda yaklaşık olarak yarıya indiren bir arama algoritmasıdır.

# Binary Search algoritmasının aşağıdaki biçimde çalışabilmesi için liste küçükten büyüğe sıralı olmalıdır.
# Algoritmanın adımları:

# 1. Listenin başlangıç ve bitiş indexlerini belirle.
# 2. Ortadaki elemanın indexini hesapla.
# 3. Ortadaki elemanı aranan değer ile karşılaştır.
#    - Eşitse eleman bulunmuştur.
#    - Aranan değer daha küçükse sol tarafa geç.
#    - Aranan değer daha büyükse sağ tarafa geç.
# 4. Arama alanı bitene kadar işlemleri tekrarla.


# ORTA NOKTANIN HESAPLANMASI

sayilar = [10, 20, 30, 40, 50, 60, 70]

sol = 0
sag = len(sayilar) - 1

orta = (sol + sag) // 2

print("Sol index:", sol)
print("Sağ index:", sag)
print("Orta index:", orta)
print("Ortadaki eleman:", sayilar[orta])

# BINARY SEARCH ALGORİTMASI

def binary_search(liste, aranan):

    sol = 0
    sag = len(liste) - 1

    while sol <= sag: # Arama yapılabilecek eleman olduğu sürece devam et.
        orta = (sol + sag) // 2

        if liste[orta] == aranan: # Aranan değer ortadaki elemana eşitse:
            return orta  
        elif aranan < liste[orta]: # Aranan değer ortadaki elemandan küçükse listenin sol tarafında aramaya devam et.
            sag = orta - 1
        else: # Aranan değer ortadaki elemandan büyükse listenin sağ tarafında aramaya devam et.
            sol = orta + 1
    return -1


sayilar = [10, 20, 30, 40, 50, 60, 70]
sonuc = binary_search(sayilar, 60)
print("Arama sonucu:", sonuc)


# BÖLÜM 4 - LINEAR SEARCH VE BINARY SEARCH KARŞILAŞTIRMASI

# LINEAR SEARCH

# - Sıralı veya sırasız listelerde çalışabilir.
# - Elemanları sırayla kontrol eder.
# - En iyi durumda 1 karşılaştırma yapar.
# - En kötü durumda n elemanı kontrol eder.
# Zaman karmaşıklığı:
# Best Case  : O(1)
# Worst Case : O(n)

# BINARY SEARCH

# - Sıralı liste gerektirir.
# - Arama alanını her adımda yaklaşık yarıya indirir.
# - En iyi durumda 1 karşılaştırma yapar.
# Zaman karmaşıklığı:
# Best Case  : O(1)
# Worst Case : O(log n)


# BÖLÜM 5 - SIRALAMA ALGORİTMALARINA GİRİŞ

# Sıralama algoritmalarında sık kullanılan iki işlem:

# 1. Comparison (Karşılaştırma)
# 2. Swap (Yer değiştirme)


# İki değişkenin değerini değiştirme

a = 10
b = 20

temp = a # C dilinden bildiğimiz geçici değişken yöntemi:
a = b
b = temp

print(a, b)

# Python'da alternatif yöntem:

a = 10
b = 20

a, b = b, a

print(a, b)

# Liste elemanlarının yerini değiştirme

sayilar = [50, 20, 30]
sayilar[0], sayilar[1] = sayilar[1], sayilar[0]

print(sayilar)


# BÖLÜM 6 - BUBBLE SORT (KABARCIK SIRALAMASI)

# Bubble Sort, yan yana bulunan elemanları karşılaştırır.

# Elemanlar yanlış sıradaysa yerleri değiştirilir.

# Küçükten büyüğe sıralamada her tam geçiş sonunda
# sıralanmamış bölümün en büyük elemanı sona taşınır.

# Bu işlem liste sıralanana kadar tekrarlanır.


def bubble_sort(liste):

    n = len(liste)

    # Dış döngü geçiş sayısını belirler.

    for i in range(n - 1):

        # İç döngü komşu elemanları karşılaştırır.
        # Her geçişte bir eleman doğru konumuna yerleştiği için karşılaştırma alanı küçülür.

        for j in range(n - 1 - i):
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = (liste[j + 1], liste[j])

        print(f"{i + 1}. geçiş:", liste)

    return liste


sayilar = [5, 3, 8, 1, 2]
print("Başlangıç:", sayilar)
sonuc = bubble_sort(sayilar)
print("Sıralanmış liste:", sonuc)

# Bu fonksiyon orijinal listeyi de değiştirir.
# Zaman karmaşıklığı: O(n²)


# BÖLÜM 7 - SELECTION SORT (SEÇMELİ SIRALAMA)

# Selection Sort, sıralanmamış bölüm içerisindeki en küçük elemanı bulur.
# Bulunan en küçük elemanı sıralanmamış bölümün ilk elemanı ile yer değiştirir.

# Algoritmanın adımları:

# 1. Listenin ilk elemanını en küçük kabul et.
# 2. Kalan elemanları kontrol et.
# 3. Gerçek en küçük elemanın indexini bul.
# 4. En küçük elemanı ilk eleman ile değiştir.
# 5. Sıralanmamış bölüm için işlemi tekrarla.


def selection_sort(liste):

    n = len(liste)

    for i in range(n - 1):

        # Sıralanmamış bölümün ilk elemanını en küçük eleman olarak kabul ediyoruz.

        min_index = i

        for j in range(i + 1, n): # Sıralanmamış bölümde en küçük elemanı arıyoruz.
            if liste[j] < liste[min_index]:
                min_index = j

        if min_index != i: # En küçük elemanı doğru konuma taşıyoruz.

            liste[i], liste[min_index] = (liste[min_index], liste[i])

        print(f"{i + 1}. geçiş:", liste)

    return liste

sayilar = [64, 25, 12, 22, 11]
print("Başlangıç:", sayilar)
print("Sonuç:", selection_sort(sayilar))

# Best Case  : O(n²)
# Worst Case : O(n²)

# Liste zaten sıralı olsa bile en küçük elemanı bulmak için karşılaştırmalar yapılır.


# BÖLÜM 8 - INSERTION SORT (EKLEMELİ SIRALAMA)

# Insertion Sort, elemanları sıralı bölüm içerisindeki doğru konumlarına yerleştirerek çalışır.
# Oyun kartlarını elimizde sıralamaya benzetilebilir.
# Listenin ilk elemanı sıralı kabul edilir.
# Sonraki elemanlar sırayla alınır ve sıralı bölümde bulunmaları gereken konuma yerleştirilir.
# Büyük elemanlar sağa kaydırılarak yeni eleman için uygun konum oluşturulur.


def insertion_sort(liste):

    n = len(liste)

    for i in range(1, n): # İlk eleman sıralı kabul edildiği için ikinci elemandan başlıyoruz.
        key = liste[i] # Yerleştirilecek elemanı saklıyoruz.
        j = i - 1 # Sıralı bölümün son elemanının indexi.

        while j >= 0 and liste[j] > key: # key değerinden büyük olan elemanları bir konum sağa kaydırıyoruz.
            liste[j + 1] = liste[j]
            j -= 1

        liste[j + 1] = key # key değerini doğru konuma yerleştiriyoruz.
        print(f"{i}. geçiş:", liste)

    return liste

sayilar = [5, 3, 8, 1, 2]
print("Başlangıç:", sayilar)
print("Sonuç:", insertion_sort(sayilar))

# Best Case  : O(n)
# Worst Case : O(n²)

# Özellikle küçük ve büyük ölçüde sıralı listelerde etkili bir algoritmadır.


# BÖLÜM 9 - PYTHON'DA HAZIR ARAMA YÖNTEMLERİ

# Python'da arama yapmak için her zaman kendi algoritmamızı yazmamız gerekmez.

# in OPERATÖRÜ

sayilar = [10, 20, 30, 40, 50]

print(30 in sayilar)
print(100 in sayilar)


if 30 in sayilar:
    print("Aranan değer bulundu.")
else:
    print("Aranan değer bulunamadı.")

# in operatörü elemanın konumunu döndürmez. Elemanın bulunup bulunmadığını belirtir.


# index() METODU

sayilar = [10, 20, 30, 40, 50]

print(sayilar.index(30))

# index() aranan elemanın ilk bulunduğu index değerini döndürür.
# Eleman bulunamazsa ValueError hatası oluşur.


# count() METODU

sayilar = [10, 20, 30, 20, 40, 20]

print(sayilar.count(20))

# count() bir elemanın listede kaç kez bulunduğunu döndürür.



# BÖLÜM 10 - PYTHON'DA HAZIR SIRALAMA YÖNTEMLERİ

# Python'da iki temel hazır sıralama yöntemi vardır:

# sort()   : Liste metodudur.
# sorted() : Python'un yerleşik fonksiyonudur.


# sort() METODU

sayilar = [45, 12, 78, 23, 9]
sayilar.sort()
print(sayilar)

# sort() orijinal listeyi değiştirir. Varsayılan olarak küçükten büyüğe sıralar.
# sort() listeyi doğrudan değiştirir. Yeni bir liste döndürmez.

sayilar = [45, 12, 78, 23, 9]
sayilar.sort(reverse=True) # Büyükten küçüğe sıralama
print(sayilar)


# sorted() FONKSİYONU

sayilar = [45, 12, 78, 23, 9]
sirali = sorted(sayilar)

print("Orijinal:", sayilar)
print("Sıralı:", sirali)

# sorted() yeni bir liste oluşturur. Orijinal listeyi değiştirmez.


# Tuple sıralama

sayilar = (30, 10, 20)
sonuc = sorted(sayilar)

print(sonuc)
print(type(sonuc))


# sorted() tuple, set ve diğer iterable veri yapılarıyla da kullanılabilir.
# Sonuç her zaman bir listedir.


# String ifadeleri sıralama

isimler = ["Mehmet", "Zeynep", "Ali", "Ayşe"]
isimler.sort()
print(isimler)

# Python stringleri Unicode karakter sırasına göre karşılaştırır.
# Varsayılan sıralama her zaman Türkçe sözlük sıralamasıyla aynı sonucu vermez.


# 10. HAFTA - KONU ÖZETİ

# ARAMA ALGORİTMALARI
#
# Linear Search    : Elemanları sırayla kontrol eder.
# Binary Search    : Arama alanını yarıya indirir.
#
# SIRALAMA ALGORİTMALARI
#
# Bubble Sort      : Komşu elemanları karşılaştırır.
# Selection Sort   : En küçük elemanı seçer.
# Insertion Sort   : Elemanı doğru konuma yerleştirir.
#
# PYTHON HAZIR YÖNTEMLERİ
#
# in               : Elemanın varlığını kontrol eder.
# index()          : İlk eşleşmenin indexini döndürür.
# count()          : Elemanın tekrar sayısını döndürür.
# sort()           : Orijinal listeyi sıralar.
# sorted()         : Yeni bir sıralı liste oluşturur.
# reverse=True     : Ters sıralama yapar.

