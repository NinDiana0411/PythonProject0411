# def hitung_total(harga, jumlah):
#     return harga * jumlah

# total = hitung_total(10000, 3)
# print(total)

# integer
# 10, 20, 30, 40, 

# string
# abcdefg
# 123456
# /, -, .

# boolean
# true
# false

def hitung_total(harga, jumlah):
    subtotal = harga * jumlah
    diskon = subtotal * 10
    return subtotal, diskon, subtotal - diskon


try: 
    harga = int(input("Masukan harga barang (Rp): ")) 
    jumlah = int(input("Masukan jumlah barang: "))

    if harga < 0 or jumlah <= 0:
        print("Harga harus > 0 dan jumlah harus > 0")
    else:
        subtotal, diskon, total = hitung_total(harga, jumlah)

        print("\n--- Rincian Belanja ---")
        print(f"Subtotal : Rp{subtotal:,}")
        print(f"Diskon : Rp{diskon:,}")
        print(f"Total : Rp{total:,}")

except ValueError:
    print("Masukan angka bulat tanpa titik atau koma")