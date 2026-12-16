# PYTHON PROGRAMLAMA - HAFTA 11
# SAYISAL HESAPLAMALAR VE YÖNTEMLER
# Numerical Computations and Methods


# 1. SAYISAL HESAPLAMALARA GİRİŞ

# Sayısal hesaplama, matematiksel problemlerin bilgisayar yardımıyla hesaplanmasıdır.

# Analitik çözüm:
# Matematiksel işlemlerle kesin çözüm elde edilir.

# Sayısal çözüm:
# Belirli algoritmalar kullanılarak yaklaşık çözüm elde edilir.

# Örneğin:
# x^2 - 2 = 0 denkleminin pozitif kökü sqrt(2)'dir.
# Ancak bu sayının ondalık gösterimi sonsuzdur.
# Bilgisayar bu değeri sınırlı hassasiyetle temsil eder.

import math

print("\n===== 1. SAYISAL HESAPLAMALAR =====")

print(math.sqrt(2)) # 1.4142135623730951

print(math.pi) # 3.141592653589793

print(math.e) # 2.718281828459045


# 2. FLOATING POINT PRECISION  (KAYAN NOKTALI SAYI HASSASİYETİ)

# Bilgisayarlar sayıları ikilik sayı sistemiyle temsil eder.
# Bazı ondalıklı sayılar ikilik sistemde sonlu sayıda basamakla tam olarak gösterilemez.

# Örneğin 0.1 ve 0.2 sayıları float veri tipinde yaklaşık olarak saklanır.

print("\n===== 2. FLOATING POINT =====")

a = 0.1
b = 0.2

print(a + b)

print(a + b == 0.3)

# Daha fazla basamak göstererek sayının yaklaşık temsilini inceleyebiliriz.

print(format(0.1, ".20f"))

# Her ondalıklı sayı bu sorunu oluşturmaz.
# Örneğin 0.5 ikilik sistemde tam olarak gösterilebilir.

print(format(0.5, ".20f"))


# 3. YUVARLAMA VE SAYI BİÇİMLENDİRME

print("\n===== 3. YUVARLAMA =====")

number = 3.141592653589793

# round(sayi, basamak_sayisi)

print(round(number, 2))

print(round(number, 4))

print(round(number, 6))

# f-string ile ekrana yazdırılan basamak sayısı kontrol edilebilir.

print(f"{number:.2f}")
print(f"{number:.4f}")
print(f"{number:.6f}")

# f-string yalnızca gösterimi değiştirir. Değişkenin içerisindeki asıl değer değişmez.

print(number)

# Python round() fonksiyonu, tam ortada kalan değerlerde çift sayıya yuvarlama yapar.

print(round(2.5))  # 2
print(round(3.5))  # 4
print(round(4.5))  # 4
print(round(5.5))  # 6

# Float temsilinden kaynaklanan bir örnek:

print(round(2.675, 2))


# 4. FLOAT SAYILARIN KARŞILAŞTIRILMASI

print("\n===== 4. FLOAT KARŞILAŞTIRMA =====")

a = 0.1 + 0.2
b = 0.3

print(a == b)

# Tolerans:
# İki değer arasındaki kabul edilebilir farktır.

tolerance = 0.000001

if abs(a - b) < tolerance:
    print("Sayılar yaklaşık olarak eşittir.")
else:
    print("Sayılar eşit değildir.")

# Python'da bunun için hazır bir fonksiyon da vardır.

print(math.isclose(a, b))

# abs_tol: Mutlak tolerans
# rel_tol: Bağıl tolerans

print(math.isclose(a, b, rel_tol=0, abs_tol=0.000001))

# Sıfıra yakın değerleri karşılaştırırken mutlak tolerans özellikle önemlidir.

print(math.isclose(0, 0.0000001, abs_tol=0.000001))


# 5. HATA ANALİZİ (ERROR ANALYSIS)

# Sayısal yöntemlerde elde edilen yaklaşık değer ile gerçek değer arasındaki farkı incelememiz gerekir.

# Mutlak hata (Absolute Error):
# |Gerçek Değer - Yaklaşık Değer|

# Bağıl hata (Relative Error):
# Mutlak Hata / |Gerçek Değer|

# Yüzde hata (Percentage Error):
# Bağıl Hata * 100

print("\n===== 5. HATA ANALİZİ =====")

exact_value = math.pi
approximate_value = 3.14

absolute_error = abs(exact_value - approximate_value)

relative_error = absolute_error / abs(exact_value)

percentage_error = relative_error * 100

print("Referans değer:", exact_value)
print("Yaklaşık değer:", approximate_value)
print("Mutlak hata:", absolute_error)
print("Bağıl hata:", relative_error)
print("Yüzde hata:", percentage_error)


# 7. MATH MODÜLÜ

print("\n===== 7. MATH MODÜLÜ =====")

# Python'un standart matematik kütüphanesidir.
# Harici kurulum gerektirmez.

# 7.1. Matematiksel sabitler

print(math.pi)
print(math.e)
print(math.tau)  # 2 * pi


# 7.2. Karekök ve üs alma

print(math.sqrt(25))  # 5.0
print(math.sqrt(2))

print(math.pow(2, 3))  # 8.0
print(2 ** 3)          # 8

# math.pow() float döndürür.
# ** operatörü tam sayılarla kullanıldığında negatif olmayan tam sayı üsleri için int döndürebilir.

print(type(math.pow(2, 3)))
print(type(2 ** 3))


# 7.3. Yuvarlama fonksiyonları

print(math.floor(4.7))  # 4
print(math.ceil(4.2))   # 5
print(math.trunc(4.9))  # 4

# Negatif sayılarda farkı inceleyelim.

print(math.floor(-4.7))  # -5
print(math.ceil(-4.7))   # -4
print(math.trunc(-4.7))  # -4

# floor: Sayıdan büyük olmayan en büyük tam sayı.
# ceil : Sayıdan küçük olmayan en küçük tam sayı.
# trunc: Kesirli kısmı atar.


# 7.4. Faktöriyel

print(math.factorial(5)) # 5*4*3*2*1=120

print(math.factorial(0)) # 1

# Faktöriyel fonksiyonunu kendimiz yazalım.

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i

    return result


print(factorial(5))
print(math.factorial(5))


# 7.5. EBOB ve EKOK

print(math.gcd(24, 36)) # Greatest Common Divisor

print(math.lcm(24, 36)) # Least Common Multiple

# EBOB için Öklid algoritması

def gcd(a, b):

    a = abs(a)
    b = abs(b)

    while b != 0:
        a, b = b, a % b

    return a


print(gcd(24, 36))


# 7.6. Logaritma

print(math.log(10))      # Doğal logaritma
print(math.log10(100))   # 2.0
print(math.log2(8))      # 3.0
print(math.log(81, 3))   # 4.0


print(math.log2(1024))


# 7.7. Üstel fonksiyon

print(math.exp(1)) # e^1

print(math.exp(2)) # e^2


# 7.8. Trigonometrik fonksiyonlar

# Python'un trigonometrik fonksiyonları açıları radyan cinsinden kabul eder.

print(math.sin(math.pi / 2))

print(math.cos(math.pi))

print(math.tan(math.pi / 4))

# Dereceden radyana dönüşüm

angle = 30
radian = math.radians(angle)

print("Radyan:", radian)
print("Sinüs:", math.sin(radian))
print("Kosinüs:", math.cos(radian))

# Radyandan dereceye dönüşüm

print(math.degrees(math.pi))

