import string
"""
buat program yang:
a. Menerima input password dari user
b. Cek apakah password punya:
    1. Minimal 1 huruf (ascii_letters)
    2. Minimal 1 angka (digits)
    3. Minimal 1 simbol (punctuation)
    4. Tidak ada whitespace (whitespace)
    5. Hitung skor kekuatan
    6. Tampilkan hasil pakai f-string
"""

print("=" * 40)
user = input("Masukan Password: ")
print("=" * 40)
skor = 0

# cek angka
if any(char in string.digits for char in user):
    skor += 1 
    print("Benar, Password memiliki digit")
else:
    print("Salah, Password tidak memiliki digit")

# cek simbol 
if any(char in string.punctuation for char in user):
    skor += 1
    print("Benar, Password memiliki symbol unik")
else:
    print("Salah, Password tidak memiliki symbol unik")

# cek huruf ascii
if any(char in string.ascii_letters for char in user):
    skor += 1 
    print("Benar, Password memiliki karakter ascii")
else:
    print("Salah, Password tidak memiliki karakter ascii")

# cek whitespace
if not any(char in string.whitespace for char in user):
    skor += 1 
    print("Benar, Password tidak memiliki white space")
else:
    print("Salah, Password memiliki white space")


## Print hasil skor
if skor == 4:
    print("Kuat")
elif skor == 3:
    print("Lumayan")
elif skor == 2:
    print("Perbaiki")
elif skor <= 1:
    print("Lemah")




