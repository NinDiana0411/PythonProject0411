# =====================================================================
# exercice_6.py — Menggambar karpet, bonus
# Jalankan dengan: python3 exercice_6.py
# =====================================================================
#
# SOAL:
#   Aturannya sama dengan Exercice 3 (tidak boleh print langsung), tetapi
#   sekarang boleh juga memakai garis_miring() untuk '/' dan
#   garis_miring_terbalik() untuk '\'.
#   Gambar karpet (a), (b), (c) seperti di lembar soal.
#
#   (Di lembar soal asli: barre_1 = garis_miring, barre_2 =
#    garis_miring_terbalik.)
#
#   Sebelum membaca file ini, pastikan kamu sudah paham exercice_3.py
#   (perulangan bertingkat, indentasi, range mulai dari 0, dan
#   int(input())), karena semua konsep itu dipakai lagi di sini.
#
# ---------------------------------------------------------------------
# CARA BERPIKIR UNTUK SOAL POLA
# ---------------------------------------------------------------------
#   Jangan langsung menulis kode. Lakukan ini dulu:
#     1. Gambar polanya di kertas berpetak kecil.
#     2. Tulis nomor baris (i) di kiri dan nomor kolom (j) di atas,
#        mulai dari 0.
#     3. Lingkari kotak-kotak yang isinya berbeda (misalnya bintang).
#     4. Cari HUBUNGAN antara i dan j untuk kotak-kotak yang dilingkari.
#   Hubungan itulah yang nanti menjadi kondisi if.
#   ANALOGI: Detektif yang mengumpulkan petunjuk dan mencari polanya
#   sebelum menyebut siapa pelakunya.
# =====================================================================


# ---------------------------------------------------------------------
# Fungsi "stempel" yang diberikan soal
# ---------------------------------------------------------------------
# Sama seperti di exercice_3.py, ditambah dua stempel garis miring.
# end='' artinya "jangan pindah baris setelah mencetak", supaya simbol
# berikutnya muncul di sebelah kanan, bukan di bawah.

def bintang():
    print('*', end='')


def pagar():
    print('#', end='')


def baris_baru():
    print()


def garis_miring():
    print('/', end='')


def garis_miring_terbalik():
    # KENAPA DITULIS '\\' (dua kali)?
    #   Di Python, tanda '\' di dalam teks punya arti khusus: ia adalah
    #   "kode rahasia" untuk karakter istimewa. Contoh: '\n' artinya
    #   baris baru, '\t' artinya tab. Kalau kita tulis '\' sendirian,
    #   Python mengira kita mau memulai kode rahasia dan menunggu huruf
    #   berikutnya.
    #   Untuk mengatakan "aku benar-benar mau tanda \ biasa", kita tulis
    #   dua kali: '\\'. Yang tercetak di layar tetap hanya SATU '\'.
    #   ANALOGI: Di aplikasi chat, kalau kamu ingin menulis tanda *
    #   apa adanya (bukan untuk menebalkan huruf), kamu harus memberi
    #   tanda khusus dulu supaya aplikasinya tidak salah paham.
    print('\\', end='')


# ---------------------------------------------------------------------
# (a) Bingkai: tepi luar '*', bagian dalam '#'.
#     *********
#     *#######*
#     *#######*
#     *********
# ---------------------------------------------------------------------
# KAPAN SEBUAH KOTAK BERADA DI TEPI?
#   Kalau dia ada di salah satu dari 4 sisi:
#     i == 0           -> baris paling atas
#     i == tinggi - 1  -> baris paling bawah
#     j == 0           -> kolom paling kiri
#     j == lebar - 1   -> kolom paling kanan
#
# KENAPA tinggi - 1, BUKAN tinggi?
#   Karena range(tinggi) berhenti di tinggi - 1. Contoh tinggi = 9:
#   barisnya bernomor 0, 1, 2, ..., 8. Tidak ada baris nomor 9! Jadi
#   baris terakhir adalah 9 - 1 = 8. Kesalahan "kurang satu / lebih satu"
#   ini adalah salah satu kesalahan paling sering di pemrograman.
#   ANALOGI: 9 anak berbaris dan diberi nomor mulai dari 0. Anak
#   terakhir bernomor 8, bukan 9.
#
# KENAPA PAKAI or?
#   Kotak sudah termasuk tepi kalau SATU SAJA syaratnya benar. Kotak di
#   pojok kiri atas memenuhi dua syarat sekaligus (i == 0 dan j == 0),
#   dan itu tidak masalah; tetap dihitung tepi.
#
#   ANALOGI: Bingkai foto. Kayu bingkainya ada di keempat sisi, fotonya
#   ada di tengah.
def karpet_a(lebar, tinggi):
    for i in range(tinggi):
        for j in range(lebar):
            if i == 0 or i == tinggi - 1 or j == 0 or j == lebar - 1:   # di tepi
                bintang()
            else:                                                       # di dalam
                pagar()
        baris_baru()


# ---------------------------------------------------------------------
# (b) Diagonal: satu '*' per baris, dari kanan atas ke kiri bawah.
#     #########*      <- baris 0, bintang di kolom 9
#     ########*#      <- baris 1, bintang di kolom 8
#     #######*##      <- baris 2, bintang di kolom 7
#     ...
#     *#########      <- baris 9, bintang di kolom 0
# ---------------------------------------------------------------------
# BAGAIMANA MENEMUKAN RUMUS j == lebar - 1 - i?
#   Buat tabel (untuk lebar = 10):
#     baris i | kolom bintang
#        0    |      9
#        1    |      8
#        2    |      7
#   Perhatikan: setiap i naik 1, kolomnya turun 1. Dan jumlah keduanya
#   selalu 9 (0+9, 1+8, 2+7). Jadi i + j = 9 = lebar - 1.
#   Pindahkan i ke ruas kanan: j = lebar - 1 - i.
#
#   ANALOGI: Bidak catur yang turun satu baris sambil bergeser satu
#   kotak ke kiri. Mulai dari pojok kanan atas, berakhir di pojok kiri
#   bawah. Kotak lainnya kosong (#).
#
# Catatan: kalau polanya dari kiri atas ke kanan bawah, rumusnya lebih
# sederhana: j == i.
def karpet_b(lebar, tinggi):
    for i in range(tinggi):
        for j in range(lebar):
            if j == lebar - 1 - i:
                bintang()
            else:
                pagar()
        baris_baru()


# ---------------------------------------------------------------------
# (c) Berlian dari '/' dan '\'.
#     ####/\####
#     ###/##\###
#     ##/####\##
#     #/######\#
#     /########\
#     \########/
#     #\######/#
#     ##\####/##
#     ###\##/###
#     ####\/####
# ---------------------------------------------------------------------
# KENAPA CARANYA BERBEDA DARI (a) DAN (b)?
#   Di sini kita TIDAK memeriksa setiap kotak satu per satu dengan if.
#   Kita langsung MENGHITUNG berapa banyak '#' yang dibutuhkan di setiap
#   bagian baris. Satu baris dipecah jadi 5 potongan:
#       [# kiri]  /  [# tengah]  \  [# kanan]
#   Kedua cara sama-sama benar; cara ini lebih mudah untuk bentuk
#   segitiga karena kita tidak perlu merumuskan kondisi yang rumit.
#
#   ANALOGI: Atap rumah dan bayangannya di air.
#     - Setengah atas = atap segitiga (/\) yang melebar ke bawah.
#     - Setengah bawah = pantulannya di air (\/) yang menyempit ke bawah.
#
# MENGHITUNG SETENGAH ATAS (lebar = 10, jadi setengah = 5):
#     baris i | # kiri | # tengah | # kanan | hasil
#        0    |   4    |    0     |    4    | ####/\####
#        1    |   3    |    2     |    3    | ###/##\###
#        2    |   2    |    4     |    2    | ##/####\##
#        4    |   0    |    8     |    0    | /########\
#   Polanya:
#     # kiri   = setengah - 1 - i   (berkurang 1 tiap baris)
#     # tengah = 2 * i              (bertambah 2 tiap baris, karena '/'
#                                    geser ke kiri DAN '\' geser ke
#                                    kanan, masing-masing 1 kotak)
#     # kanan  = sama dengan kiri   (karena berliannya simetris)
#   Cek: 4 + 1 + 0 + 1 + 4 = 10 = lebar. Setiap baris pasti berjumlah
#   sama dengan lebar.
#
# MENGHITUNG SETENGAH BAWAH (kebalikannya):
#     baris i | # kiri | # tengah | # kanan | hasil
#        0    |   0    |    8     |    0    | \########/
#        1    |   1    |    6     |    1    | #\######/#
#        4    |   4    |    0     |    4    | ####\/####
#   Polanya:
#     # kiri   = i                       (bertambah 1 tiap baris)
#     # tengah = 2 * (setengah - 1 - i)
#     # kanan  = i
#   Perhatikan juga: atas pakai '/' lalu '\', bawah pakai '\' lalu '/'.
#
# KENAPA for j in range(0) TIDAK ERROR?
#   range(0) itu kosong, jadi perulangannya dijalankan 0 kali (tidak
#   mencetak apa-apa). Itulah yang terjadi di baris pertama, saat bagian
#   tengahnya memang tidak ada isinya.
#
# KENAPA PAKAI // 2?
#   // adalah pembagian bulat. 10 // 2 = 5. Kalau pakai /, hasilnya 5.0
#   (desimal), dan range() menolak bilangan desimal -> error.
#
# Catatan: fungsi ini dirancang untuk karpet PERSEGI dengan ukuran
# GENAP (lebar = tinggi, misalnya 10 x 10), seperti contoh di soal.
def karpet_c(lebar, tinggi):
    setengah = lebar // 2

    # Setengah atas: [#...] / [##...] \ [#...]
    for i in range(tinggi // 2):
        for j in range(setengah - 1 - i):   # '#' sebelah kiri
            pagar()
        garis_miring()                      # '/'
        for j in range(2 * i):              # '#' di tengah
            pagar()
        garis_miring_terbalik()             # '\'
        for j in range(setengah - 1 - i):   # '#' sebelah kanan
            pagar()
        baris_baru()

    # Setengah bawah: [#...] \ [##...] / [#...]
    for i in range(tinggi // 2):
        for j in range(i):                          # '#' sebelah kiri
            pagar()
        garis_miring_terbalik()                     # '\'
        for j in range(2 * (setengah - 1 - i)):     # '#' di tengah
            pagar()
        garis_miring()                              # '/'
        for j in range(i):                          # '#' sebelah kanan
            pagar()
        baris_baru()


# =====================================================================
# Bagian menjalankan program
# =====================================================================
# int(input(...)): input() selalu memberi TEKS, int() mengubahnya
# menjadi ANGKA supaya bisa dipakai oleh range(). (Penjelasan lengkap
# ada di bagian bawah exercice_3.py.)
#
# Contoh di lembar soal: karpet (a) 9 x 9, karpet (b) dan (c) 10 x 10.
# Untuk karpet (c), masukkan ukuran persegi yang genap, misalnya 10.

lebar = int(input('Masukkan lebar karpet: '))
tinggi = int(input('Masukkan tinggi karpet: '))

print('--- Karpet (a) ---')
karpet_a(lebar, tinggi)
print('--- Karpet (b) ---')
karpet_b(lebar, tinggi)
print('--- Karpet (c) ---')
karpet_c(lebar, tinggi)
