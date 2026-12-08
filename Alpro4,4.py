kode_nota = input("Masukkan kode nota: ")
nama_pembeli = input("Masukkan nama pembeli: ")

# Barang pertama
nama1 = input("Nama barang 1: ")
harga1 = float(input("Harga barang 1: "))
jumlah1 = int(input("Jumlah barang 1: "))
total1 = harga1 * jumlah1

# Barang kedua
nama2 = input("Nama barang 2: ")
harga2 = float(input("Harga barang 2: "))
jumlah2 = int(input("Jumlah barang 2: "))
total2 = harga2 * jumlah2

# Barang ketiga
nama3 = input("Nama barang 3: ")
harga3 = float(input("Harga barang 3: "))
jumlah3 = int(input("Jumlah barang 3: "))
total3 = harga3 * jumlah3

# Menghitung subtotal
subtotal = total1 + total2 + total3

# Input diskon dan ongkir
diskon_persen = float(input("Masukkan diskon (%): "))
ongkir = float(input("Masukkan ongkir: "))

# Menghitung nominal diskon
nominal_diskon = subtotal * diskon_persen / 100

# Menghitung total pembayaran
total_bayar = subtotal - nominal_diskon + ongkir

# Input uang yang diterima
uang_diterima = float(input("Uang yang diterima: "))

# Menghitung kembalian
kembalian = uang_diterima - total_bayar

print("\n" + "=" * 75)
print("NOTA PEMBELIAN")
print("=" * 75)

print("Kode Nota dan Pembeli: ", end="")
print(kode_nota, nama_pembeli, sep=" / ")

print("\n" + "-" * 75)

# Judul kolom
print(
    "No.".ljust(5),
    "Nama Barang".ljust(22),
    "Jumlah".rjust(8),
    "Harga Satuan".rjust(18),
    "Total".rjust(18),
    sep=""
)

print("-" * 75)

# Data barang
print(
    "1".ljust(5),
    nama1.ljust(22),
    str(jumlah1).rjust(8),
    "{:,.2f}".format(harga1).rjust(18),
    "{:,.2f}".format(total1).rjust(18),
    sep=""
)

print(
    "2".ljust(5),
    nama2.ljust(22),
    str(jumlah2).rjust(8),
    "{:,.2f}".format(harga2).rjust(18),
    "{:,.2f}".format(total2).rjust(18),
    sep=""
)

print(
    "3".ljust(5),
    nama3.ljust(22),
    str(jumlah3).rjust(8),
    "{:,.2f}".format(harga3).rjust(18),
    "{:,.2f}".format(total3).rjust(18),
    sep=""
)

# Rincian pembayaran
print("\n" + "=" * 75)
print("RINCIAN PEMBAYARAN")
print("=" * 75)

print("Subtotal          : Rp {:,.2f}".format(subtotal))
print("Diskon ({}%)      : Rp {:,.2f}".format(
    diskon_persen, nominal_diskon
))
print("Ongkir            : Rp {:,.2f}".format(ongkir))

print("-" * 75)

print("Total Bayar       : Rp {:,.2f}".format(total_bayar))
print("Uang Diterima     : Rp {:,.2f}".format(uang_diterima))
print("Kembalian         : Rp {:,.2f}".format(kembalian))

print("=" * 75)
print("TERIMA KASIH TELAH BERBELANJA!")
print("=" * 75)

print("-" * 75)