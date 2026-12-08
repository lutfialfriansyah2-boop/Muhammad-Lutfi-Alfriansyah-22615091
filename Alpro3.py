# Program Biodata Mahasiswa Python

#Meminta pengguna memasukkan data diri
import string


nama = input("Masukkan nama Anda: ")

while nama.strip() == "":
    print("Nama tidak boleh kosong!")
    nama = input("Masukkan nama Anda: ")

nim = input("Masukkan NIM Anda: ")

while nim.strip() == "":
    print("NIM tidak boleh kosong!")
    nim = input("Masukkan NIM Anda: ")

prodi = input("Masukkan program studi Anda: ")
favorite = input("Masukkan kata favorit Anda: ")

# Meminta Kata Yang Ingin Diganti
kata_lama = input("Masukkan kata yang ingin diganti: ")
kata_baru = input("Masukkan kata pengganti: ")

#Garis Pembatas
print("\n" + "=" * 30)

# Menampilkan Biodata Mahasiswa
print(" BIODATA MAHASISWA")
print("=" * 30)
print("Nama :", nama)
print("NIM :", nim)
print("Program Studi:", prodi)
print("Kalimat Favorit:", favorite)

# 2. Mengubah huruf besar dan kecil
print("\n--- Nama Huruf Besar dan Kecil ---")
print("Huruf Besar :", nama.upper())
print("Huruf Kecil :", nama.lower())

# 3. Menghitung jumlah karakter nama
print("\n--- Jumlah Karakter Nama ---")
print("Jumlah karakter:", len(nama))

# 4. Menampilkan karakter pertama dan terakhir
print("\n--- Karakter Nama ---")
print("Karakter pertama:", nama[0])
print("Karakter terakhir:", nama[-1])

# 5. Mengambil tiga karakter pertama NIM
print("\n--- Tiga Karakter Pertama NIM ---")
print("Tiga karakter pertama:", nim[:3])

# 6. Membuat kalimat sapaan
print("\n--- Kalimat Sapaan ---")
sapaan = "Halo, " + nama + "! Selamat belajar Python."
print(sapaan)

# 7. Mengganti satu kata dalam kalimat favorit
print("\n--- Mengganti Kata Favorit ---")
favorite_baru = favorite.replace(kata_lama, kata_baru)
print("Kalimat setelah diganti:", favorite_baru)

# 8. Memisahkan dan menggabungkan kembali kata
print("\n--- Memisahkan dan Menggabungkan Kata ---")
daftar_kata = favorite.split()
kalimat_gabung = "-".join(daftar_kata)
print("Daftar kata:", daftar_kata)
print("Kalimat dengan tanda hubung:", kalimat_gabung)

# 9. Garis pembatas menggunakan pengulangan 
print("\n" + "=" * 30)
print("\tPROGRAM SELESAI")
print("=" * 30)