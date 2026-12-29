"""
Proyek:
    1. Meminta jumlah mata kuliah dari pengguna (memakai try/except) untuk validasi
    2. Loop untuk meminta nilai tiap mata kuliah, simpan dalam list
    3. Buat fungsi rata_rata(nilai) dan fungsi grade(rata) dengan if/elif/else
    4. Cetak daftar nilai di atas rata-rata memakai list comprehension
    5. Tampilkan hasil dengan f-string
"""

while True:
    try:
        user = int(input('Masukan Jumlah Mata Kuliah: '))
        if user <= 0:
            print('Jumlah Harus Lebih dari 0')
            continue
        break
    except ValueError:
        print("Harus Berupa Angka")
    finally:
        print("Good!")

ask_nilai = []
for i in range (user):
    while True:
        try:
            nilai_mk = int(input(f'Masukan Nilai Untuk Mata Kuliah ke-{i + 1}: '))
            ask_nilai.append(nilai_mk)
            break
        except ValueError:
            print("Nilai Harus Berupa Angka")

def rata_rata(nilai):
    if not nilai:
        return 0
    return sum(nilai) / len(nilai)

print(f"Rata-rata: {rata_rata(ask_nilai): .2f}")