"""Sintaks Dasar, Indentasi, Variabel, dan Tipe Data."""


def contoh_sintaks_indentasi() -> None:
    # Python Indentation -> ini komentar
    print("Hallo World")

    if 5 > 3:
        print("5 lebih dari pada 3")
    else:
        print("5 kurang dari 3")


def latihan_indentasi() -> None:
    name = "Ryan Ademaputra"
    print(name)

    algoritmik = 2 + 3
    if algoritmik == 4:
        print("Siap Belajar")
    else:
        print("Tidak Siap Belajar")


def contoh_variabel_dan_tipe_data() -> None:
    nama = "Ryan Ademaputra"  # str
    umur = 20                 # int
    tinggi = 168.9            # float
    aktif = True              # bool

    print(type(nama))
    print(type(umur))
    print(type(tinggi))
    print(type(aktif))


def main() -> None:
    print("=== Contoh Sintaks & Indentasi ===")
    contoh_sintaks_indentasi()

    print("\n=== Latihan Indentasi ===")
    latihan_indentasi()

    print("\n=== Variabel & Tipe Data ===")
    contoh_variabel_dan_tipe_data()


if __name__ == "__main__":
    main()
