# ============================================================
# CATATAN PYTHON: EXCEPTION
# ============================================================


# 1. JENIS-JENIS EXCEPTION
# ------------------------------------------------------------

# ValueError
# Tipe datanya sesuai, tetapi nilainya tidak bisa digunakan.
# int("helo")

# TypeError
# Tipe data tidak didukung oleh operasi tersebut.
# print("20" + 1)

# ZeroDivisionError
# Pembagi bernilai nol dalam operasi pembagian atau modulus.
# print(10 / 0)
# print(10 % 0)

# NameError
# Nama variabel atau fungsi yang dipakai belum didefinisikan.
# nama = "Nindia"
# print(namaa)

# IndexError
# Indeks berada di luar jangkauan. Indeks "Halo" adalah 0 sampai 3.
# teks = "Halo"
# print(teks[4])

# FileNotFoundError
# File yang dibuka tidak ditemukan.
# with open("catatan.txt", "r", encoding="utf-8") as file:
#     print(file.read())

# SyntaxError
# Kode melanggar aturan penulisan Python.

# Contoh 1: Kurung tutup hilang.
# print("Halo"

# Contoh 2: Tanda titik dua hilang setelah kondisi if.
# nilai = 80
# if nilai >= 75
#     print("Lulus")

# IndentationError
# Indentasi tidak sesuai dengan struktur blok kode.

# Contoh 1: Isi blok if tidak menjorok ke dalam.
# nilai = 80
# if nilai >= 75:
# print("Lulus")

# Contoh 2: Baris menjorok tanpa pembuka blok.
# print("Halo")
#     print("Nindia")

# Contoh 3: Indentasi kembali ke tingkat yang tidak pernah dibuka.
# nilai = 80
# if nilai >= 75:
#         print("Lulus")
#     print("Selamat")


# 2. TRY, EXCEPT, DAN FINALLY
# ------------------------------------------------------------
# try     -> Jalankan kode yang mungkin memunculkan exception.
# except  -> Tangani exception yang jenisnya cocok.
# finally -> Jalankan kode saat keluar dari struktur try,
#            baik operasi berhasil maupun terjadi exception.

# try:
#     umur = int(input("Umur: "))
#     print("Umur kamu:", umur)
# except ValueError:
#     print("Umur harus berupa bilangan bulat.")
# finally:
#     print("Program selesai.")

# Coba masukkan 20, lalu jalankan ulang dan masukkan "dua puluh".
# Pesan "Program selesai." muncul pada kedua percobaan.


# 3. MENANGANI BEBERAPA JENIS EXCEPTION
# ------------------------------------------------------------
# Gunakan beberapa blok except jika responsnya berbeda.
# "as error" menyimpan objek exception agar detailnya bisa ditampilkan.

# try:
#     pembilang = int(input("Masukkan pembilang: "))
#     pembagi = int(input("Masukkan pembagi: "))
#     hasil = pembilang / pembagi
#     print("Hasilnya adalah:", hasil)
# except ValueError as error:
#     print("Kedua input harus berupa bilangan bulat.")
#     print("Detail ValueError:", error)
# except ZeroDivisionError as error:
#     print("Pembagi tidak boleh nol.")
#     print("Detail ZeroDivisionError:", error)
# finally:
#     print("Program selesai.")


# 4. HIERARKI EXCEPTION
# ------------------------------------------------------------
# Berikut sebagian hierarki exception bawaan Python.
#
# BaseException
# ├── KeyboardInterrupt
# ├── SystemExit
# └── Exception
#     ├── ArithmeticError
#     │   ├── ZeroDivisionError
#     │   ├── OverflowError
#     │   └── FloatingPointError
#     ├── BufferError
#     ├── LookupError
#     │   ├── IndexError
#     │   └── KeyError
#     ├── ValueError
#     ├── TypeError
#     ├── NameError
#     ├── OSError
#     │   ├── FileNotFoundError
#     │   └── PermissionError
#     └── SyntaxError
#         └── IndentationError

# BaseException adalah kelas dasar semua exception bawaan.
# Exception adalah kelas induk untuk sebagian besar error aplikasi.
#
# Blok except yang menyebut kelas induk juga menangkap turunannya.
# Jika menangani keduanya, tulis kelas turunan lebih dulu.
# Python menjalankan blok except pertama yang cocok.


# 5. CONTOH PENANGANAN EXCEPTION BERDASARKAN HIERARKI
# ------------------------------------------------------------

# ArithmeticError adalah kelas induk untuk kesalahan aritmetika.
# Contoh ini menangkap ZeroDivisionError melalui kelas induknya.
# try:
#     hasil = 10 / 0
# except ArithmeticError:
#     print("Terjadi kesalahan aritmetika.")

# OverflowError bisa muncul saat hasil operasi terlalu besar
# untuk representasi numerik yang digunakan.
# import math
#
# try:
#     print(math.exp(1000))
# except OverflowError:
#     print("Hasil terlalu besar untuk operasi ini.")

# LookupError adalah kelas induk dari IndexError dan KeyError.

# IndexError: indeks di luar jangkauan.
# teks = "Halo"
#
# try:
#     print(teks[10])
# except IndexError:
#     print("Posisi karakter tidak tersedia.")

# KeyError: kunci tidak ada di dictionary.
# siswa = {"nama": "Nindia"}
#
# try:
#     print(siswa["umur"])
# except KeyError as error:
#     print(f"Kunci {error} tidak ditemukan.")

# Tabel pembeda antara SyntaxError, IndentationError, dan Kesalahan Logika:
# 1.  Kejadian: kurang tanda kurung penutup
#     Jenis masalah: SyntaxError
#     Yang perlu diperiksa: Kelengkapan pasangan tanda kurung

# 2.  Kejadian: Kurang ":" setelah "if"
#     Jenis masalah: SyntaxError
#     Yang perlu diperiksa: Struktur penulisan percabangan nya

# 3.  Kejadian: Baris menjorok tanpa pembuka blok
#     Jenis masalah: IndentationError
#     Yang perlu diperiksa: Identasi setelah pembuka blok

# 4.  Kejadian: Kembali ke tingkat identasi yang tidak sesuai
#     Jenis masalah: IndentationError
#     Yang perlu diperiksa: Konsistensi tingkat blok nya.

# 5.  Kejadian: Kode berada di blok yang tidak sesuai tujuan, tetapi struktur nya valid
#     Jenis masalah: Kesalahan Logika
#     Yang perlu diperiksa: proses atau alir yang diinginkan.

umur = 16

# if umur >= 17:
#     print("CUkup umur")

# if umur >= 17:
# print("Cukup umur")

if umur >= 17:
    print("Cukup umur")

