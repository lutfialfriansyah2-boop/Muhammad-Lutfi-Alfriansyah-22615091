# ==========================================
# PROGRAM MENGHITUNG BANGUN DATAR DAN RUANG
# NIM  : ISI 22615091
# Nama : ISI Muhammd Lutfi Alfriansyah
# ==========================================

print("================================")
print(" KALKULATOR BANGUN DATAR DAN RUANG")
print("================================")

print("\nPilih bangun yang ingin dihitung:")
print("1. Segitiga")
print("2. Persegi")
print("3. Persegi Panjang")
print("4. Trapesium")
print("5. Kubus")
print("6. Balok")
print("7. Tabung")
print("8. Bola")
print("9. Lingkaran")
print("10. Kerucut")

pilihan = int(input("\nMasukkan pilihan (1-10): "))

pi = 3.14

# Menghitung Segitiga
if pilihan == 1:
    alas = float(input("Masukkan alas: "))
    tinggi = float(input("Masukkan tinggi: "))

    luas = 0.5 * alas * tinggi

    print("Luas Segitiga =", luas)

# Menghitung Persegi
elif pilihan == 2:
    sisi = float(input("Masukkan panjang sisi: "))

    luas = sisi * sisi

    print("Luas Persegi =", luas)

# Menghitung Persegi Panjang
elif pilihan == 3:
    panjang = float(input("Masukkan panjang: "))
    lebar = float(input("Masukkan lebar: "))

    luas = panjang * lebar

    print("Luas Persegi Panjang =", luas)

# Menghitung Trapesium
elif pilihan == 4:
    atas = float(input("Masukkan sisi atas: "))
    bawah = float(input("Masukkan sisi bawah: "))
    tinggi = float(input("Masukkan tinggi: "))

    luas = 0.5 * (atas + bawah) * tinggi

    print("Luas Trapesium =", luas)

# Menghitung Kubus
elif pilihan == 5:
    sisi = float(input("Masukkan panjang sisi: "))

    volume = sisi * sisi * sisi

    print("Volume Kubus =", volume)

# Menghitung Balok
elif pilihan == 6:
    panjang = float(input("Masukkan panjang: "))
    lebar = float(input("Masukkan lebar: "))
    tinggi = float(input("Masukkan tinggi: "))

    volume = panjang * lebar * tinggi

    print("Volume Balok =", volume)

# Menghitung Tabung
elif pilihan == 7:
    jari = float(input("Masukkan jari-jari: "))
    tinggi = float(input("Masukkan tinggi: "))

    volume = pi * jari * jari * tinggi

    print("Volume Tabung =", volume)

# Menghitung Bola
elif pilihan == 8:
    jari = float(input("Masukkan jari-jari: "))

    volume = (4/3) * pi * jari * jari * jari

    print("Volume Bola =", volume)

# Menghitung Lingkaran
elif pilihan == 9:
    jari = float(input("Masukkan jari-jari: "))

    luas = pi * jari * jari

    print("Luas Lingkaran =", luas)

# Menghitung Kerucut
elif pilihan == 10:
    jari = float(input("Masukkan jari-jari: "))
    tinggi = float(input("Masukkan tinggi: "))

    volume = (1/3) * pi * jari * jari * tinggi

    print("Volume Kerucut =", volume)

else:
    print("Pilihan tidak tersedia!")

print("\nTerima kasih telah menggunakan program ini.")