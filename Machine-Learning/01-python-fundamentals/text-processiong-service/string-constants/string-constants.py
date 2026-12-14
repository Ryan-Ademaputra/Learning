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
## Mengambil 4 number secara acak 
pin = "".join(random.choice(string.digits) for _ in range (4))
print(pin)

## program mengecek apakah user hanya mengetik angka
# cek apakah user hanya mengetik angka
password_user = "12345"

if all(char in string.digits for char in password_user):
    print("Input valid, isinya angka semua")
else:
    print("Input tidak valid")

# String.hexdigits = 0-9 + a-f + A-F
print(string.hexdigits)
## Program cek string hexadesimal
s = "A10E"
print(all(c in string.hexdigits for c in s)) # True

s = "zxcv"
print(all(a in string.hexdigits for a in s)) # False

# String.octadigits
print(string.octdigits)

## Program OctaDigits
z = "114"
print(all(r in string.octdigits for r in z)) # True

y = "989"
print(all(x in string.octdigits for x in y)) # False

# String.punctuation
print(string.punctuation) # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~

## Program ek apakah string mengandung tanda baca
s = "hello!"
print(any(c in string.punctuation for c in s))

## Program hapus semua tanda baca dari string
s1 = "@!&*@&!$(@!$hello, world! apa kabar?"
delete = ''.join(c for c in s1 if c not in string.punctuation)
print(delete)

## Program hitung tanda baca yang ada dalam string
s2 = "!@#$aku%^&*(_++_)!@!##@@$))@)_(@#))"
print(sum(c in string.punctuation for c in s2))

# string.printable
print(string.printable) # 0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~

## Program tanpa whitespace
s3 = string.digits + string.ascii_letters + string.punctuation
print(s3)

# string.whitespace
print(string.whitespace)