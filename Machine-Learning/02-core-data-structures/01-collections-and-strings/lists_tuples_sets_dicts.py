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

# Latihan Lists Indexing dan slicing

# List
hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]

# Soal
  # 1. Elemen pertama → "Senin"
  # 2. Elemen terakhir (index negatif) → "Minggu"
  # 3. Elemen ke-3 → "Rabu"
  # 4. Hari kerja (Senin–Jumat) → ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat']
  # 5. Weekend (2 elemen terakhir, index negatif) → ['Sabtu', 'Minggu']
  # 6. Tengah minggu (Rabu–Jumat) → ['Rabu', 'Kamis', 'Jumat']
  # 7. Loncat 2-2 dari awal (step) → ['Senin', 'Rabu', 'Jumat', 'Minggu']
  # 8. Dibalik urutannya → ['Minggu', 'Sabtu', 'Jumat', 'Kamis', 'Rabu', 'Selasa', 'Senin']
# Jawaban
Elemen_pertama = hari[0]
print("Soal 1", Elemen_pertama)

Elemen_akhir = hari[-1]
print("Soal 2", Elemen_akhir)

Elemen_ketiga = hari[2]
print("Soal 3", Elemen_ketiga)

hari_kerja = hari[0:5]
print("Soal 4", hari_kerja)

Weekend = hari[-2:]
print("Soal 5", Weekend)

Tengah_minggu = hari[2:5]
print("Soal 6", Tengah_minggu)

loncat = hari [::2]
print("Soal 7", loncat)

dibalik = hari[::-1]
print("Soal 8", dibalik)


# Tuples
## (1, 2, 3)
# Data tetap yang tiak boleh diubah

# Sets
## {1, 2, 3}
# Menyimpan anggota unik dan cek keanggotaan melalui in

# Dictionaries
## {"k": "v"}
# Menyimpan pasangan yang berati key: value. untuk metadata, mapping, label, json
