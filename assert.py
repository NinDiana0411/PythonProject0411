# assert kondisi, "Pesan kalau kondisi nya salah"

# def hitung_total(harga, jumlah):
#     kondisi = jumlah > 0
    
#     assert harga >= 0, "Harga tidak boleh negatif"
#     assert kondisi, "Jumlah harus lebih dari 0"

#     return harga * jumlah

# print(hitung_total(10000, 3))
# print(hitung_total(10000, 2))

assert (10, 20) == 26 # apakah tuple 10 dan 20 itu sama dengan angka 26?
# pastikan tuple (10, 20) sama dengan angka 26

assert (10 + 20) == 30 # true
assert (10 + 20) == 26 # false

assert (10 + 20) == 30 , "hasil penjumlahan tidak sesuai"
# assert mempunyai 2, yang pertama kondisi, yang kedua pesan kalau kondisinya salah atau false