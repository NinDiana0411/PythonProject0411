import re

# kode = input("Masukan kode peserta: ").strip().upper()
# pola = r"PY-[0-9]{3}"

# if re.fullmatch(pola, kode):
#     print("Kode valid")
# else:
#     print("Kode tidak valid. contoh yang benar: PY-017")

# Cara membaca pola:
# - PY- = harus ada tulisan Py- persis seperti itu.
# - [0-9] = satu digit dari 0 sampai 9
# - {3} bagian sebelumnya, harus digit, dan harus muncul tepat tiga kali

pola = r"[0-9]{4}"
print(bool(re.fullmatch(pola, "0123")))
print(bool(re.fullmatch(pola, "123")))
print(bool(re.fullmatch(pola, "12A3")))

# if "123" == "345" = false
# if "123" == "345" = true

pola = r"[A-Z]{2}-[0-9]{3}"