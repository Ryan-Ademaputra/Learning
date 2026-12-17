try:
    angka = int(input('Masukan Angka: '))
    print(10 / angka)
except ValueError:
    print('Itu bukan angka')
except ZeroDivisonError:
    print('Tidak bisa dibagi nol')
else:
    print('Tidak ada error')
finally:
    print('Selesai')