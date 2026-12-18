kata = "Python"

print(len(kata)) # = 6
print(kata[0]) # = P
print(kata[-1]) # = n
print("th" in kata) # = True
print("pyhton" == kata) # = False

for huruf in kata:
    print(huruf)

# Esacape sequence, raw string, dan formatted input
# Escape sequence adalah kondisi yang diawali dengan "\" untuk menuliskan karakter khusus. 
# Contoh: "\n" = pindah baris
# "\t" = tab
# "\\"

print("Baris satu\nBaris Dua") # Tampil dalam 2 baris
print(r"Baris satu\nBaris Dua") # formatted r = digunakan supaya escape sequence tidak berfungsi
print("Nama\tNindy")
print("Dia berkata, \"Halo!\"")

print("C:\\nama\\tugas")
print(r"C:\\nama\\tugas")

# formatted string
nama = "Nindy"
umur = 20
rata_rata = 87.5
print(f"Rata-rata {nama}: {rata_rata:.0f}")
print(f"Mahasiswa yang bernama {nama}, memiliki umur {umur}")