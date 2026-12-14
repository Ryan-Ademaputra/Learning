# Print all ASCII letters
import string # ascii_letters
import random # mengambil karakter secara random
# menampilkan a-z
print(string.ascii_letters) 

# Program ascii to get random letter
random_teks = "".join(random.choice(string.ascii_letters) for _ in range (10))
print (random_teks)

# (ASCII lowercase and uppercase)
print(string.ascii_lowercase)
print(string.ascii_uppercase)

# String.digits = 0-9
print(string.digits)

# Mengambil 4 number secara acak 
pin = "".join(random.choice(string.digits) for _ in range (4))
print(pin)

# program mengecek apakah user hanya mengetik angka

## cek apakah user hanya mengetik angka
password_user = "12345"

if all(char in string.digits for char in password_user):
    print("Input valid, isinya angka semua")
else:
    print("Input tidak valid")
