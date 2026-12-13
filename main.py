
# BLM101 - 1. Proje
# Sanal Kapilar ile 4-Bit Tam Toplayici (Full Adder) Simulatoru (SADE SURUM)
#
# Bu programda Python'in hazir "+" operatoru KULLANILMAZ.
# Toplama islemi sadece mantik kapilariyla (AND, OR, NOT, XOR) yapilir.

# ---------------------------------------------------------------
# 1) MANTIK KAPILARI (girisler ve cikislar sadece 0 veya 1)
# ---------------------------------------------------------------

def AND(a, b):
    # Iki giris de 1 ise 1, diger durumlarda 0 dondurur.
    if a == 1 and b == 1:
        return 1
    return 0


def OR(a, b):
    # Girislerden en az biri 1 ise 1 dondurur.
    if a == 1 or b == 1:
        return 1
    return 0


def NOT(a):
    # Girisin tersini dondurur.
    if a == 1:
        return 0
    return 1


def XOR(a, b):
    # Girisler FARKLI ise 1 dondurur. (a veya b) ve (ikisi birden degil)
    return AND(OR(a, b), NOT(AND(a, b)))


# ---------------------------------------------------------------
# 2) TOPLAYICILAR
# ---------------------------------------------------------------

def half_adder(a, b):
    # Yari toplayici: iki biti toplar.
    toplam = XOR(a, b)
    elde = AND(a, b)
    return toplam, elde


def full_adder(a, b, cin):
    # Tam toplayici: a + b + onceki basamaktan gelen elde (cin)
    toplam1, elde1 = half_adder(a, b)         # once a ve b toplanir
    toplam, elde2 = half_adder(toplam1, cin)  # sonra cin eklenir
    cout = OR(elde1, elde2)                   # elde varsa 1 olur
    return toplam, cout


# ---------------------------------------------------------------
# 3) GIRIS KONTROLU
# ---------------------------------------------------------------

def gecerli_mi(metin):
    # 4 karakter olmali ve sadece 0 ve 1 icermeli.
    if len(metin) != 4:
        return False
    for harf in metin:
        if harf != "0" and harf != "1":
            return False
    return True


# ---------------------------------------------------------------
# 4) ANA PROGRAM (yukaridan asagiya sirayla calisir)
# ---------------------------------------------------------------

print("=== 4-Bit Tam Toplayici (Full Adder) Simulatoru ===")

sayi1 = input("1. sayiyi girin (4 bit, orn: 1011): ")
while not gecerli_mi(sayi1):
    print("Hatali giris! Sadece 0 ve 1 ile 4 haneli bir sayi girin.")
    sayi1 = input("1. sayiyi girin (4 bit, orn: 1011): ")

sayi2 = input("2. sayiyi girin (4 bit, orn: 0110): ")
while not gecerli_mi(sayi2):
    print("Hatali giris! Sadece 0 ve 1 ile 4 haneli bir sayi girin.")
    sayi2 = input("2. sayiyi girin (4 bit, orn: 0110): ")

elde = 0       # en sagdaki basamakta baslangic eldesi 0'dir
sonuc = ""     # sonuc bitleri buraya yazilacak

print("\nAdim adim toplama (sagdan sola):")

# i = 3, 2, 1, 0 -> yani en sagdaki bitten baslayip sola dogru gideriz
for i in range(3, -1, -1):
    a = int(sayi1[i])     # 1. sayinin i. biti
    b = int(sayi2[i])     # 2. sayinin i. biti

    toplam, yeni_elde = full_adder(a, b, elde)

    print("Basamak", 3 - i, ": a =", a, " b =", b,
          " gelen elde =", elde, " -> toplam =", toplam, " elde =", yeni_elde)

    sonuc = f"{toplam}{sonuc}"   # yeni biti sonucun soluna ekle
    elde = yeni_elde             # elde bir sonraki basamaga gider

print("\n4 bitlik sonuc       :", sonuc)
print("Son elde (tasma biti):", elde)

if elde == 1:
    print("Tasma var! 5 bitlik gercek sonuc:", f"{elde}{sonuc}")
else:
    print("Tasma yok.")
