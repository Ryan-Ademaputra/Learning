"""Operasi Angka (Numbers) dan Manipulasi String."""


def contoh_angka() -> None:
    a = 10
    b = 3

    print(a + b)   # dijumlahkan = 13
    print(a / b)   # dibagi = 3.333... (hasil selalu float)
    print(a // b)  # pembagian bulat = 3
    print(a % b)   # sisa bagi = 1
    print(a ** b)  # pangkat = 1000


def contoh_string() -> None:
    kata = "Machine Learning"
    print(len(kata))
    print(kata.upper())
    print(kata.lower())
    print(kata[0])
    print(kata[0:7])
    print(kata.replace("Machine", "Deep"))

    nama = "Ryan"
    print(f"Hallo, {nama}!")


def latihan_string() -> None:
    nama = " Belajar python "
    print(nama.strip())
    print(nama.upper())
    print(len(nama))


def main() -> None:
    print("=== Contoh Angka ===")
    contoh_angka()

    print("\n=== Contoh String ===")
    contoh_string()

    print("\n=== Latihan String ===")
    latihan_string()


if __name__ == "__main__":
    main()
