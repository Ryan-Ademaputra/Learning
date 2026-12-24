def sapa(n: str, x = 'Hallo') -> None:
    print (f'{n}, {x}')

def jumlah(n: list) -> int:
    return sum(n)

def main() -> None:
    name = input("SIapa Nama kamu ")
    sapa (name)

    # 2. Minta jumlah data validasi sampai benar
    while True:
        try:
            inputan = int(input("Masukan Nilai"))
            if inputan <= 0:
                print("Harus lebih dari 0")
                continue
            break
        
        except ValueError:
            print("Masukan Angka")
    
    # 3. Kumpulkan nilai sebanyakn inputan
    nilai = []
    for i in range (inputan):
        while True:
            try:
                nilai_input = int(input("Masukan Nilai"))
                nilai.append(nilai_input)
                break
            except ValueError:
                print("Masukan angka")
    
    # 4. Tampilkan hasil
    print("Nilai yang dimasukan:", nilai)
    print("Total:", jumlah(nilai))

if __name__ == "__main__":
    main()