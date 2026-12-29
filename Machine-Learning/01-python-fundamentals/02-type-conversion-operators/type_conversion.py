"""Konversi Tipe Data (Type Conversion / Casting)."""


def contoh_type_conversion() -> None:
    print(int("25"), type(int("25")))
    print(float("3.5"), type(float("3.5")))
    print(str(100), type(str(100)))
    print(bool(0), type(bool(0)))

    umur = int(input("Umur: "))
    print(umur + 1)


def latihan_penjumlahan_input() -> None:
    x = input("Masukan bilangan pertama: ")
    y = input("Masukan bilangan kedua: ")

    # Tanpa konversi int(), input() berupa string sehingga digabungkan (concatenation)
    print("Sebagai string:", x + y)
    print("Setelah konversi int:", int(x) + int(y))


def main() -> None:
    print("=== Contoh Type Conversion ===")
    contoh_type_conversion()

    print("\n=== Latihan Penjumlahan Input ===")
    latihan_penjumlahan_input()


if __name__ == "__main__":
    main()
