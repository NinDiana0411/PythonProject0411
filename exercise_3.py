# =====================================================================
# exercice_3.py — Menggambar karpet
# Jalankan dengan: python3 exercice_3.py
# =====================================================================
#
# SOAL:
#   Tanpa memakai print secara langsung, dan hanya memakai fungsi
#   bintang(), pagar(), dan baris_baru(), buat fungsi karpet_a, karpet_b,
#   karpet_c, dan karpet_d yang menggambar karpet selebar `lebar` dan
#   setinggi `tinggi` dengan pola (a), (b), (c), (d) di lembar soal.
#
#   (Di lembar soal asli yang berbahasa Prancis, nama-namanya adalah
#    étoile = bintang, dièse = pagar, nouvelle_ligne = baris_baru,
#    tapis = karpet, l = lebar, h = tinggi.)
#
# ---------------------------------------------------------------------
# KONSEP 1 — Kenapa butuh DUA perulangan (for di dalam for)?
# ---------------------------------------------------------------------
#   Karpet itu bentuknya kotak: punya baris (ke bawah) dan kolom (ke
#   samping). Satu perulangan hanya bisa "berjalan" ke satu arah saja.
#   Supaya bisa mengisi seluruh kotak, kita butuh dua:
#     - perulangan LUAR  (i) -> berjalan dari baris ke baris (atas ke bawah)
#     - perulangan DALAM (j) -> berjalan dari kolom ke kolom (kiri ke kanan)
#
#   ANALOGI — Tukang memasang ubin lantai:
#     Lantai berukuran `lebar` ubin ke samping dan `tinggi` ubin ke bawah.
#     Tukang bekerja seperti ini:
#       1. Mulai dari baris paling atas.
#       2. Pasang ubin satu per satu dari kiri ke kanan  <- perulangan j
#       3. Kalau satu baris sudah penuh, pindah ke baris berikutnya
#          (inilah baris_baru())                         <- perulangan i
#       4. Ulangi sampai semua baris selesai.
#     Untuk SETIAP ubin, tukang melihat "denah" (perintah if) untuk
#     memutuskan: pasang ubin bintang (*) atau ubin pagar (#)?
#
#   Perhatikan urutannya kalau lebar = 3 dan tinggi = 2:
#     i=0: j=0, j=1, j=2, lalu turun baris
#     i=1: j=0, j=1, j=2, lalu turun baris
#   Perulangan dalam (j) selalu SELESAI DULUAN sebelum i bertambah.
#   Persis seperti jarum menit yang harus berputar penuh dulu sebelum
#   jarum jam bergeser satu angka.
#
# ---------------------------------------------------------------------
# KONSEP 2 — Kenapa range(tinggi) mulai dari 0, bukan 1?
# ---------------------------------------------------------------------
#   range(5) menghasilkan 0, 1, 2, 3, 4 (lima angka, tapi mulai dari 0).
#   Di dunia pemrograman, menghitung hampir selalu dimulai dari 0.
#   Jumlahnya tetap benar (5 kali), hanya "nomor urutnya" yang mulai
#   dari 0.
#   ANALOGI: Lantai gedung di beberapa negara: lantai dasar = lantai 0,
#   di atasnya lantai 1, dan seterusnya.
#
#   Ini PENTING untuk pola: kolom pertama adalah j = 0 (genap), jadi
#   kolom pertama dapat bintang. Kalau mulai dari 1, polanya terbalik.
#
# ---------------------------------------------------------------------
# KONSEP 3 — Kenapa baris_baru() posisinya di situ (indentasi)?
# ---------------------------------------------------------------------
#   Di Python, posisi menjorok (indentasi / spasi di depan baris) itu
#   MENENTUKAN baris kode masuk ke "kelompok" mana.
#     for i in range(tinggi):
#         for j in range(lebar):
#             bintang()         <- di dalam for j: dijalankan `lebar` kali per baris
#         baris_baru()          <- di dalam for i saja: sekali per baris
#   Kalau baris_baru() kita geser sejajar dengan bintang(), maka SETIAP
#   bintang langsung diikuti pindah baris -> karpetnya jadi satu kolom
#   memanjang ke bawah. Kalau kita geser keluar dari for i, pindah
#   barisnya cuma sekali di akhir -> semua bintang nempel jadi satu
#   baris panjang.
#   ANALOGI: Indentasi itu seperti "isi kardus". Barang di dalam kardus
#   kecil ikut terulang setiap kardus kecil itu dibuka.
#
# ---------------------------------------------------------------------
# KONSEP 4 — Operator % (sisa bagi)
# ---------------------------------------------------------------------
#   a % b = SISA dari a dibagi b.
#     7 % 2 = 1   (7 = 2*3 + 1, sisanya 1)
#     8 % 2 = 0   (8 = 2*4 + 0, tidak ada sisa)
#     7 % 3 = 1,  8 % 3 = 2,  9 % 3 = 0
#   Kenapa ini berguna? Karena hasilnya BERPUTAR terus:
#     j     : 0 1 2 3 4 5 6 7
#     j % 2 : 0 1 0 1 0 1 0 1   <- bergantian, cocok untuk pola *#*#
#     j % 3 : 0 1 2 0 1 2 0 1   <- berputar tiap 3
#   ANALOGI: Seperti anak-anak berhitung "satu-dua, satu-dua" saat
#   membagi kelompok olahraga. % 2 memberi tahu kamu sedang di hitungan
#   "satu" atau "dua". % 3 sama, tapi hitungannya "satu-dua-tiga".
#   Jadi "j % 2 == 0" artinya "j adalah bilangan genap".
# =====================================================================


# ---------------------------------------------------------------------
# Fungsi "stempel" yang diberikan soal
# ---------------------------------------------------------------------
# ANALOGI — Kotak stempel karet:
#   bintang()    = stempel bergambar bintang   *
#   pagar()      = stempel bergambar pagar     #
#   baris_baru() = bukan stempel, tapi "turun ke baris berikutnya",
#                  seperti menekan tombol Enter.
#   Setiap kali stempel dipakai, posisi kertas bergeser satu kotak ke
#   kanan. Soal melarang kita menulis langsung pakai pulpen (print),
#   jadi kita HANYA boleh menggambar dengan stempel-stempel ini.

def bintang():
    # print() biasanya otomatis pindah ke baris baru setelah mencetak.
    # end='' artinya "setelah mencetak, jangan tambahkan apa-apa"
    # (jangan pindah baris). Jadi simbol berikutnya akan muncul tepat
    # di sebelah kanannya, bukan di bawahnya.
    # ANALOGI: print() biasa itu seperti mesin tik yang setiap habis
    # mengetik langsung turun baris. end='' mematikan fitur itu.
    print('*', end='')


def pagar():
    # Sama seperti bintang(), hanya simbolnya '#'.
    print('#', end='')


def baris_baru():
    # print() tanpa isi apa pun = cetak "kosong" lalu pindah baris.
    print()


# ---------------------------------------------------------------------
# (a) Semua kotak bintang.
#     *********
#     *********
# ---------------------------------------------------------------------
# Kasus paling sederhana: tidak perlu "denah", semua ubin sama.
# Variabel i dan j tetap ada, tapi nilainya tidak dipakai; kita hanya
# butuh perulangannya terjadi sebanyak itu.
def karpet_a(lebar, tinggi):
    for i in range(tinggi):         # untuk setiap baris...
        for j in range(lebar):      # ...untuk setiap kolom di baris itu
            bintang()               # pasang bintang
        baris_baru()                # baris selesai, turun


# ---------------------------------------------------------------------
# (b) Setiap baris sama: kolom genap '*', kolom ganjil '#'.
#     *#*#*#*#*
#     *#*#*#*#*
# ---------------------------------------------------------------------
# KENAPA PAKAI j (kolom), BUKAN i (baris)?
#   Lihat polanya: kalau bergerak ke KANAN, simbolnya berganti
#   (* lalu # lalu *). Kalau bergerak ke BAWAH, simbolnya tetap sama
#   (semua baris dimulai dengan *). Jadi yang menentukan simbol hanya
#   posisi kolom, yaitu j.
#
# KENAPA HASILNYA BEGITU? Telusuri satu baris:
#   j=0 -> 0%2=0 -> genap  -> *
#   j=1 -> 1%2=1 -> ganjil -> #
#   j=2 -> 2%2=0 -> genap  -> *
#   ... dan seterusnya -> *#*#*#*#*
def karpet_b(lebar, tinggi):
    for i in range(tinggi):
        for j in range(lebar):
            if j % 2 == 0:          # kolom genap (0, 2, 4, ...)
                bintang()
            else:                   # kolom ganjil (1, 3, 5, ...)
                pagar()
        baris_baru()


# ---------------------------------------------------------------------
# (c) Papan catur: baris bergantian "*#*#..." dan "#*#*...".
#     *#*#*#*#*
#     #*#*#*#*#
# ---------------------------------------------------------------------
# KENAPA (i + j)?
#   Sekarang simbol berganti ke KANAN dan juga ke BAWAH. Jadi baris (i)
#   dan kolom (j) sama-sama berpengaruh. Triknya: jumlahkan keduanya.
#   Setiap kali kita geser satu langkah (ke kanan ATAU ke bawah),
#   i + j bertambah 1, sehingga genap/ganjilnya berganti.
#
#   Tabel nilai (i + j) untuk 3 baris x 4 kolom:
#          j=0 j=1 j=2 j=3
#     i=0:  0   1   2   3      -> * # * #
#     i=1:  1   2   3   4      -> # * # *
#     i=2:  2   3   4   5      -> * # * #
#   Genap -> *, ganjil -> #. Hasilnya persis papan catur.
#
#   ANALOGI: Papan catur asli. Kotak pojok kiri atas berwarna putih.
#   Setiap kali kamu melangkah satu kotak (ke samping atau ke bawah),
#   warnanya pasti berganti.
def karpet_c(lebar, tinggi):
    for i in range(tinggi):
        for j in range(lebar):
            if (i + j) % 2 == 0:
                bintang()
            else:
                pagar()
        baris_baru()


# ---------------------------------------------------------------------
# (d) Pola yang berulang setiap 3 baris:
#     baris ke-0 dalam kelompok : *#*#*#*#*
#     baris ke-1 dalam kelompok : #*#*#*#*#
#     baris ke-2 dalam kelompok : *********
#     (lalu kembali ke baris ke-0, dan seterusnya)
# ---------------------------------------------------------------------
# KENAPA i % 3?
#   Polanya "berulang tiap 3 baris". Kita perlu tahu: baris ini adalah
#   baris ke berapa DI DALAM kelompoknya? i % 3 menjawab itu:
#     i     : 0 1 2 3 4 5 6 7 8
#     i % 3 : 0 1 2 0 1 2 0 1 2
#   Jadi baris ke-3 (i=3) dianggap sama dengan baris ke-0, karena
#   3 % 3 = 0. Polanya "dimulai ulang" otomatis.
#
# KENAPA KONDISINYA DIGABUNG DENGAN or?
#   Ubin menjadi bintang kalau SALAH SATU dari dua hal ini benar:
#     1. i % 3 == 2               -> ini baris ketiga dalam kelompok,
#                                    yang isinya bintang semua.
#     2. (i % 3 + j) % 2 == 0     -> pola papan catur seperti (c), tapi
#                                    memakai i % 3 (bukan i) supaya
#                                    papan caturnya mulai ulang di setiap
#                                    kelompok (selalu diawali * lagi).
#   "or" artinya "atau": cukup salah satu benar, hasilnya benar.
#
#   Kenapa tidak pakai (i + j) % 2 saja? Karena satu kelompok berisi 3
#   baris (bilangan ganjil). Kalau pakai i biasa, kelompok kedua (i=3)
#   akan dimulai dengan '#', bukan '*', sehingga polanya bergeser.
#   Dengan i % 3, setiap kelompok dimulai dari nol lagi.
#
#   ANALOGI: Jadwal piket 3 hari: hari 1 si A, hari 2 si B, hari 3 si C,
#   lalu hari 4 kembali ke si A. Kita tidak perlu tahu sekarang hari
#   ke-100 atau ke-101; cukup tahu sisa baginya dengan 3.
def karpet_d(lebar, tinggi):
    for i in range(tinggi):
        for j in range(lebar):
            if i % 3 == 2 or (i % 3 + j) % 2 == 0:
                bintang()
            else:
                pagar()
        baris_baru()


# =====================================================================
# Bagian menjalankan program
# =====================================================================
# KENAPA input() HARUS DIBUNGKUS int()?
#   input() SELALU memberikan hasil berupa TEKS (string), walaupun yang
#   kamu ketik adalah angka. Kalau kamu mengetik 9, yang diterima Python
#   adalah teks "9", bukan angka 9.
#   range() butuh ANGKA, bukan teks. Jadi teksnya kita ubah dulu dengan
#   int() (singkatan dari integer = bilangan bulat).
#     input()       -> "9"  (teks)
#     int("9")      -> 9    (angka)
#   ANALOGI: Kamu menerima tulisan "sembilan" di selembar kertas. Kertas
#   itu tidak bisa langsung dipakai untuk berhitung; kamu harus
#   "membacanya" dulu menjadi angka 9 di kepalamu. int() adalah proses
#   membaca itu.
#   Kalau yang diketik bukan angka (misalnya "abc"), int() akan error
#   (ValueError), karena "abc" memang tidak bisa dibaca sebagai angka.
#
# Contoh di lembar soal memakai lebar 9 dan tinggi 9.

lebar = int(input('Masukkan lebar karpet: '))
tinggi = int(input('Masukkan tinggi karpet: '))

print('--- Karpet (a) ---')
karpet_a(lebar, tinggi)
print('--- Karpet (b) ---')
karpet_b(lebar, tinggi)
print('--- Karpet (c) ---')
karpet_c(lebar, tinggi)
print('--- Karpet (d) ---')
karpet_d(lebar, tinggi)
