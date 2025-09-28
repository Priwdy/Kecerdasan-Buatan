def luas_segitiga():
    print("\n=== Program Luas Segitiga ===")
    alas = float(input("Masukkan alas segitiga: "))
    tinggi = float(input("Masukkan tinggi segitiga: "))
    luas = 0.5 * alas * tinggi
    print(f"Luas segitiga adalah: {luas}\n")

def rata_rata_nilai():
    print("\n=== Program Rata-rata Nilai ===")
    nilai = []
    for i in range(5):
        while True:
            n = float(input(f"Masukkan nilai ujian ke-{i+1}: "))
            if 0 <= n <= 100:
                nilai.append(n)
                break
            else:
                print("Nilai Tidak Valid!!")

    rata_rata = sum(nilai) / len(nilai)
    print(f"Rata-rata nilai: {rata_rata}")

    if rata_rata >= 60:
        print("Lulus\n")
    else:
        print("Tidak Lulus\n")

def cek_genap_ganjil():
    print("\n=== Program Cek Genap atau Ganjil ===")
    angka = int(input("Masukkan sebuah angka: "))
    if angka % 2 == 0:
        print(f"{angka} adalah bilangan Genap\n")
    else:
        print(f"{angka} adalah bilangan Ganjil\n")

def kamus_mini():
    print("\n=== Kamus Mini Inggris-Indonesia ===")
    kamus = {
        "apple": "apel",
        "book": "buku",
        "cat": "kucing",
        "dog": "anjing",
        "house": "rumah"
    }

    kata = input("Masukkan kata dalam bahasa Inggris: ").lower()
    arti = kamus.get(kata)
    if arti:
        print(f"Arti kata '{kata}' adalah '{arti}'\n")
    else:
        print("Kata tidak ditemukan\n")

while True:
    print("=== MENU UTAMA ===")
    print("1. Luas Segitiga")
    print("2. Rata-rata Nilai")
    print("3. Cek Genap atau Ganjil")
    print("4. Kamus Mini Inggris-Indonesia")
    print("5. Keluar")

    pilihan = input("Pilih menu : ")

    if pilihan == "1":
        luas_segitiga()
    elif pilihan == "2":
        rata_rata_nilai()
    elif pilihan == "3":
        cek_genap_ganjil()
    elif pilihan == "4":
        kamus_mini()
    elif pilihan == "5":
        print("Terima kasih, program selesai!")
        break
    else:
        print("Pilihan tidak valid!\n")