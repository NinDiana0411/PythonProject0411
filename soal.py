# Buat program kategori nilai

# 1. Terima nama dan nilai menggunakan input()
# 2. Konversikan nilai nya menjadi int.
# 3. gunakan if elif else untuk menentukan kategori
#     Nilai 90-100 = A
#     Nilai nya 75-89 = B
#     Nilai 0-74 = C
# 4. Tampilkan nama nya dan juga kategori nilai

# ====JAWABAN====
# 1. Terima nama dan nilai menggunakan input()
nama = input("Masukan Nama: ")

# 2. Konversikan nilai nya menjadi int.
nilai = int(input("Masukan Nilai (0-100): "))

# 3. gunakan if elif else untuk menentukan kategori
# Nilai 90-100 = A
if nilai >= 90:
    kategori = "A"
# Nilai nya 75-89 = B
elif nilai >= 75:
    kategori = "B"
# Nilai 0-74 = C
else:
    kategori = "C"
    
# 4. Tampilkan nama nya dan juga kategori nilai
print("Nama: ", nama)
print("Kategori Nilai: ", kategori)
