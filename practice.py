teks = input("Masukkan teks: ")
target = input("Karakter yang dicari: ")

for karakter in teks:
    if karakter == target:
        print("Karakter ditemukan")
        break
else:
    print("Karakter tidak ditemukan")