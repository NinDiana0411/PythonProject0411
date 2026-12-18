nama = "  Belajar Python  "
nama_bersih = nama.strip()

print(nama)
print(nama_bersih)
print(nama_bersih.lower()) # digunakan untuk merubah semua menjadi lower case
print(nama_bersih.upper()) # digunakan untuk merubah semua menjadi upper case
print(nama.replace(" ", "-")) # digunakan untuk merubah semua menjadi lower case

barang = "buku,pensil,penghapus"
potongan = barang.split(",") # Split merubah String menjadi List
print(barang)
print(potongan)
print(" | ".join(potongan)) # Join merubah List/Dictionary menjadi String
print(barang.startswith("buku"))

#apa saja
#apa hahaha hhihi
#A