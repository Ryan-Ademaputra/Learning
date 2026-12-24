# 1. Fungi Luas Lingkaran
def luas(x: int) -> int:
    return  3.14 * x * x

# 2. Fungsi Rata - Rata
def rata(y: int) -> int:
    return sum(y) / len(y)

# 3. Fungsi Main
def main() -> None:
    # Luas lingkaran
    r = float(input("Masukan nilai luas lingkaran "))
    hasil_luas = luas(r)
    print("Luas lingkaran", hasil_luas)

    # Rata - rata
    x = int(input("Masukan nilai rata rata "))
    angka = []
    for i in range(x):
        angka.append(float(input(f"Masukan nilai ke-{i+1}: ")))
    hasil_rata = rata(angka)
    print("Rata-rata", hasil_rata)

    print("Hasil", hasil_luas * 2)

# Contoh Pemakaian hasil


if __name__ == "__main__":
    main()