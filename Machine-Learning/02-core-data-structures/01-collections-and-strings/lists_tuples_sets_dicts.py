# Lists, Tuples, Sets & Dictionaries

# List
## [1, 2, 3]
# Data berurutan yang sering ditambah/diubah
bilangan = [2, 4, 5, 6, 7, 8]
depan = bilangan[1:]

print("Bilangan", bilangan)
print("Elemen depan", depan)

belakang = bilangan[-1:]
print("Elemen belakang", belakang)

batasan = bilangan[1:3]
print("Elemen batasan", batasan)

elemen_awal = bilangan[:2]
print("Elemen awal", elemen_awal)

elemen_akhir = bilangan[-3:]
print("Elemen akhir", elemen_akhir)

reverse = bilangan[::-1]
print("Bilangan dibalik", reverse)


# Tuples
## (1, 2, 3)
# Data tetap yang tiak boleh diubah

# Sets
## {1, 2, 3}
# Menyimpan anggota unik dan cek keanggotaan melalui in

# Dictionaries
## {"k": "v"}
# Menyimpan pasangan yang berati key: value. untuk metadata, mapping, label, json
