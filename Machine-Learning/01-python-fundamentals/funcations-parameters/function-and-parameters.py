def sapa(nama, sapaan='hallo'):
    return f'{sapaan}, {nama}!'

print(sapa('Ryan'))
print(sapa('Ryan', 'Sekamat pagi'))
print(sapa(sapaan='Hai', nama='ari'))

def jumlah(*angka):
    return sum(angka)

print(jumlah(1, 2, 3, 4))