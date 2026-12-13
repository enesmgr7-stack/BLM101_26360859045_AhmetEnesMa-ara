[README.md](https://github.com/user-attachments/files/36291637/README.md)
# BLM101 – Dönem Projesi (1. Proje)

## Öğrenci Bilgileri

| Alan | Bilgi |
|------|-------|
| **Ad** | Ahmet Enes |
| **Soyad** | Mağara |
| **Öğrenci No** | 26360859045 |
| **Ders** | BLM101 Bilgisayar Mühendisliğine Giriş |
| **Üniversite** | Bursa Teknik Üniversitesi – Bilgisayar Mühendisliği |

## Proje Konusu

**1. Proje – Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü)**
*"Sanal Kapılar ile 4-Bit Tam Toplayıcı (Full Adder) Simülatörü"*

Kitap referansı: Chapter 2 – 2.1 Computer Architecture (Gates and Circuits)

## Repo Yapısı

```
BLM101_26360859045_AhmetEnesMagara/
├── src/
│   └── full_adder.py   # Python kaynak kodu
├── sunum.pdf           # Konu anlatım slaytı
└── README.md           # Bu dosya
```

## Kurulum ve Çalıştırma

- **Gereken Python sürümü:** Python 3.6 veya üzeri (kodda f-string kullanılmıştır).
- Ek bir kütüphane **gerekmez**; yalnızca Python'ın standart özellikleri kullanılır.

```bash
git clone https://github.com/<kullanici_adi>/BLM101_26360859045_AhmetEnesMagara.git
cd BLM101_26360859045_AhmetEnesMagara
python src/full_adder.py
```

> Bazı sistemlerde `python` yerine `python3` yazmak gerekebilir.

## Projenin Amacı

Python'ın hazır `+` operatörü **kullanılmadan**, yalnızca temel mantık kapıları
(AND, OR, NOT, XOR) fonksiyon olarak yazılıp birbirine bağlanarak iki adet
4-bitlik ikilik sayıyı toplayan bir dijital devre simülatörü geliştirilmiştir.

## Kod Mimarisi ve Fonksiyonlar

| Bölüm | Fonksiyon | Görevi |
|-------|-----------|--------|
| Mantık kapıları | `AND(a, b)` | İki giriş de 1 ise 1 döndürür. |
| | `OR(a, b)` | En az bir giriş 1 ise 1 döndürür. |
| | `NOT(a)` | Girişin tersini döndürür. |
| | `XOR(a, b)` | Girişler farklı ise 1 döndürür. `AND(OR(a,b), NOT(AND(a,b)))` olarak kurulmuştur. |
| Toplayıcılar | `half_adder(a, b)` | Yarı toplayıcı: `(toplam, elde)` döndürür. |
| | `full_adder(a, b, cin)` | Tam toplayıcı: 2 yarı toplayıcı + 1 OR kapısı; `(toplam, cout)` döndürür. |
| 4-bit toplama | `dort_bit_topla(sayi1, sayi2)` | Ripple-carry mantığıyla 4 biti sağdan sola toplar. |
| Girdi | `gecerli_mi(metin)` | Girdinin 4 karakter ve yalnızca 0/1 olduğunu denetler. |
| | `sayi_al(mesaj)` | Geçerli sayı girilene kadar tekrar sorar. |
| Ana program | `main()` | Kullanıcı etkileşimini, sonucu ve taşma durumunu yönetir. |

## Algoritma Açıklaması

### 1. Mantık kapıları
Tüm giriş ve çıkışlar yalnızca `0` veya `1`'dir. AND, OR ve NOT koşul (`if`) ile
yazılmıştır. XOR ise diğer kapılardan türetilmiştir:

```
XOR(a, b) = (a OR b) AND NOT(a AND b)
```

### 2. Yarı toplayıcı (Half Adder)
İki biti toplar, elde girişi yoktur.

| a | b | toplam = a XOR b | elde = a AND b |
|---|---|------------------|----------------|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

### 3. Tam toplayıcı (Full Adder)
Önceki basamaktan gelen eldeyi (`cin`) de toplar:

```
toplam1, elde1 = half_adder(a, b)
toplam,  elde2 = half_adder(toplam1, cin)
cout           = OR(elde1, elde2)
```

Aynı anda yalnızca biri 1 olabileceği için iki elde OR ile birleştirilir.

### 4. Ripple-Carry (dalgalı elde) toplama
`dort_bit_topla` fonksiyonu en sağdaki bitten (en anlamsız bit, indeks 3)
başlayarak `for i in range(3, -1, -1)` döngüsüyle soldaki bitlere ilerler.
Her adımda üretilen `elde`, bir sonraki basamağın `cin` değeri olur. İlk
basamakta elde girişi 0'dır. Bulunan her bit sonuç listesinin **başına**
eklenir (`insert(0, ...)`), böylece sonuç doğru sırada oluşur. Döngü bitince
kalan `elde`, **son elde / taşma bitidir**.

### 5. Taşma (Overflow)
Son elde `1` ise sonuç 4 bite sığmamıştır. Program bu durumda "Taşma var!"
mesajıyla 5 bitlik gerçek sonucu gösterir.

## Örnek Çalıştırma (1011 + 0110)

```
=== 4-Bit Tam Toplayici (Full Adder) Simulatoru ===

1. sayiyi girin (4 bit): 1011
2. sayiyi girin (4 bit): 0110

Adim adim toplama (sagdan sola):
----------------------------------------------------
Basamak 0: a=1  b=0  gelen elde=0  ->  toplam=1  elde=0
Basamak 1: a=1  b=1  gelen elde=0  ->  toplam=0  elde=1
Basamak 2: a=0  b=1  gelen elde=1  ->  toplam=0  elde=1
Basamak 3: a=1  b=0  gelen elde=1  ->  toplam=0  elde=1
----------------------------------------------------

  1011   (11)
  0110   (6)
  ----
  0001   (1)

4 bitlik sonuc      : 0001
Son elde (tasma biti): 1
Tasma var! 5 bitlik gercek sonuc: 10001 (17)
```

Kontrol: 11 + 6 = 17 = `10001`₂ ✔

## Sunum

Konu anlatımı için [sunum.pdf](sunum.pdf) dosyasına bakınız (mantık kapıları,
yarı/tam toplayıcı, ripple-carry, kod anlatımı).
