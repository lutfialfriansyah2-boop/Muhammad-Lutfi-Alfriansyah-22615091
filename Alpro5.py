# 1. Membuat list berisi tiga tuple
katalog = [
    ("Laskar Pelangi", "Andrea Hirata"),
    ("Bumi", "Tere Liye"),
    ("Negeri 5 Menara", "Ahmad Fuadi")
]

# 2. Menyimpan katalog ke file buku.txt
with open("buku.txt", "w", encoding="utf-8") as file:
    for judul, penulis in katalog:
        file.write(f"{judul} - {penulis}\n")

print("Katalog buku berhasil disimpan!")

# 3. Menambahkan satu buku baru
with open("buku.txt", "a", encoding="utf-8") as file:
    file.write("Dilan 1990 - Pidi Baiq\n")

print("Buku baru berhasil ditambahkan!")

# 4. Membaca dan menampilkan isi file
with open("buku.txt", "r", encoding="utf-8") as file:
    isi = file.read()

print("\n=== KATALOG BUKU ===")
print(isi)