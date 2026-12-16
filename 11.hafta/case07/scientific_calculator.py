import math

history = []

# 1. TEMEL MATEMATİKSEL İŞLEMLER

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        print("Hata: Bir sayı sıfıra bölünemez.")
        return None

    return a / b

# 2. BİLİMSEL MATEMATİKSEL İŞLEMLER

def power(a, b):
    if a == 0 and b < 0:
        print("Hata: Sıfırın negatif kuvveti alınamaz.")
        return None

    if a < 0 and not float(b).is_integer():
        print("Hata: Sonuç reel sayı olmayabilir.")
        return None

    return a ** b

def square_root(number):
    if number < 0:
        print("Hata: Negatif sayının karekökü alınamaz.")
        return None

    return math.sqrt(number)

def factorial(number):
    if number < 0 or not number.is_integer():
        print("Hata: Faktöriyel için negatif olmayan tam sayı giriniz.")
        return None

    return math.factorial(int(number))

def natural_log(number):
    if number <= 0:
        print("Hata: Logaritma için pozitif sayı giriniz.")
        return None

    return math.log(number)

def logarithm(number):
    if number <= 0:
        print("Hata: Logaritma için pozitif sayı giriniz.")
        return None

    return math.log10(number)

# 3. TRİGONOMETRİK İŞLEMLER

def sine(angle):
    radian = math.radians(angle)
    return math.sin(radian)

def cosine(angle):
    radian = math.radians(angle)
    return math.cos(radian)

def tangent(angle):
    radian = math.radians(angle)

    # Tanjant 90, 270, -90 gibi açılarda tanımsızdır.
    if angle % 180 == 90:
        print("Hata: Bu açıda tanjant tanımsızdır.")
        return None

    return math.tan(radian)

# 4. YUVARLAMA İŞLEMLERİ

def round_number(number, digits):
    return round(number, digits)

def floor_number(number):
    return math.floor(number)

def ceil_number(number):
    return math.ceil(number)

# 5. İŞLEM GEÇMİŞİ

def save_history(operation, result):
    if result is not None:
        if isinstance(result, float):
            result_text = f"{result:.12g}"
        else:
            result_text = str(result)

        record = f"{operation} = {result_text}"
        history.append(record)
        print("Sonuç:", result_text)


def show_history():
    print("\n======= İŞLEM GEÇMİŞİ =======")

    if len(history) == 0:
        print("Henüz işlem yapılmadı.")
        return

    for i in range(len(history)):
        print(f"{i + 1}. {history[i]}")

    print("\nToplam işlem sayısı:", len(history))

# 6. ANA MENÜ

def show_menu():

    print("\n======= SCIENTIFIC CALCULATOR =======")
    print("1. Toplama")
    print("2. Çıkarma")
    print("3. Çarpma")
    print("4. Bölme")
    print("5. Üs Alma")
    print("6. Karekök")
    print("7. Faktöriyel")
    print("8. Logaritma")
    print("9. Trigonometrik İşlemler")
    print("10. Yuvarlama İşlemleri")
    print("11. İşlem Geçmişi")
    print("0. Çıkış")

# 7. PROGRAMIN ÇALIŞMASI

while True:

    show_menu()

    choice = input("Seçiminiz: ")

    if choice == "1": # TOPLAMA
        a = float(input("Birinci sayı: "))
        b = float(input("İkinci sayı: "))
        result = add(a, b)

        save_history(f"{a:g} + {b:g}", result)

    elif choice == "2": # ÇIKARMA
        a = float(input("Birinci sayı: "))
        b = float(input("İkinci sayı: "))
        result = subtract(a, b)

        save_history(f"{a:g} - {b:g}", result)

    elif choice == "3": # ÇARPMA
        a = float(input("Birinci sayı: "))
        b = float(input("İkinci sayı: "))
        result = multiply(a, b)

        save_history(f"{a:g} * {b:g}", result)

    elif choice == "4": # BÖLME
        a = float(input("Bölünen: "))
        b = float(input("Bölen: "))
        result = divide(a, b)

        save_history(f"{a:g} / {b:g}", result)

    elif choice == "5": # ÜS ALMA
        a = float(input("Taban: "))
        b = float(input("Üs: "))
        result = power(a, b)

        save_history(f"{a:g} ^ {b:g}", result)

    elif choice == "6": # KAREKÖK
        number = float(input("Sayı: "))
        result = square_root(number)

        save_history(f"sqrt({number:g})", result)

    elif choice == "7": # FAKTÖRİYEL
        number = float(input("Sayı: "))
        result = factorial(number)

        save_history(f"{number:g}!", result)

    elif choice == "8": # LOGARİTMA
        print("\n======= LOGARİTMA =======")
        print("1. Doğal Logaritma (ln)")
        print("2. 10 Tabanında Logaritma (log)")
        log_choice = input("Seçiminiz: ")

        if log_choice == "1":
            number = float(input("Sayı: "))
            result = natural_log(number)

            save_history(f"ln({number:g})", result)

        elif log_choice == "2":
            number = float(input("Sayı: "))
            result = logarithm(number)

            save_history(f"log({number:g})", result)

        else:
            print("Hata: Geçersiz logaritma seçimi.")

    elif choice == "9": # TRİGONOMETRİK İŞLEMLER
        print("\n======= TRİGONOMETRİ =======")
        print("1. Sinüs")
        print("2. Kosinüs")
        print("3. Tanjant")
        trig_choice = input("Seçiminiz: ")

        if trig_choice == "1":
            angle = float(input("Açı (derece): "))
            result = sine(angle)

            save_history(f"sin({angle:g}°)", result)

        elif trig_choice == "2":
            angle = float(input("Açı (derece): "))
            result = cosine(angle)

            save_history(f"cos({angle:g}°)", result)

        elif trig_choice == "3":
            angle = float(input("Açı (derece): "))
            result = tangent(angle)

            save_history(f"tan({angle:g}°)", result)

        else:
            print("Hata: Geçersiz trigonometrik işlem.")

    elif choice == "10": # YUVARLAMA İŞLEMLERİ
        print("\n======= YUVARLAMA =======")
        print("1. Belirtilen basamağa yuvarlama")
        print("2. Aşağı yuvarlama (floor)")
        print("3. Yukarı yuvarlama (ceil)")
        round_choice = input("Seçiminiz: ")

        if round_choice == "1":
            number = float(input("Sayı: "))
            digits = int(input("Basamak sayısı: "))
            result = round_number(number, digits)

            save_history(f"round({number:g}, {digits})", result)

        elif round_choice == "2":
            number = float(input("Sayı: "))
            result = floor_number(number)

            save_history(f"floor({number:g})", result)

        elif round_choice == "3":
            number = float(input("Sayı: "))
            result = ceil_number(number)

            save_history(f"ceil({number:g})", result)

        else:
            print("Hata: Geçersiz yuvarlama seçimi.")

    elif choice == "11": # İŞLEM GEÇMİŞİ
        show_history()

    elif choice == "0": # ÇIKIŞ
        print("Hesap makinesi kapatılıyor.")
        print("Toplam yapılan işlem:", len(history))
        break

    else: # GEÇERSİZ MENÜ SEÇİMİ
        print("Hata: Geçersiz menü seçimi.")
