nama = input("Masukkan nama : ")
catatan = input("Masukkan catatan anda: ")

try:
    with open("catatan_harian.txt", "a", encoding="ASCII") as file:
        file.write(f"{nama} : {catatan}\n")
        
except UnicodeEncodeError:
    print("Gunakan hanya huruf alfabet dan angka")
except FileNotFoundError:
    print("Folder tidak ditemukan")

else:
    print("Catatan berhasil ditambahkan!")

    try: 
         with open("catatan_harian.txt", "r", encoding="utf-8") as file:
            isi = file.read()
            print("\nIsi Catatan")
            print(isi)

    except FileNotFoundError:
        print("Folder tidak ditemukan saat dibaca")
