# dict atau didctionary itu adalah sebuah pasangan kunci dan nilai
# dictionary ini digunakan untuk menyimpan data dalam bentuk key:value atau kunci:nilai

mahasiswa = {
    "nama": "Nindia",
    "umur": "20",
    "jurusan": "informatika"
}

print(mahasiswa["nama"])
print(mahasiswa["jurusan"])

mahasiswa["jurusan"] = "electrical" # ubah value dari jurusan menjadi electrical
print(mahasiswa["jurusan"]) 

mahasiswa["tempat_tinggal"] = "France" # tambahkan data tempat tinggal di data mahasiswa
print(mahasiswa) 

