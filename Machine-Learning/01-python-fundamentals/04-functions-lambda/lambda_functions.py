"""Fungsi Anonim (Lambda) dan Penggunaannya sebagai Key Sorting."""


def contoh_lambda() -> None:
    kuadrat = lambda x: x ** 2
    print("Kuadrat 4:", kuadrat(4))

    data = [(1, "c"), (2, "a"), (3, "b")]
    data.sort(key=lambda item: item[1])
    print("Sort berdasarkan huruf:", data)


def latihan_sort_panjang_kata() -> None:
    buah = ["pisang", "strawberi", "mangga"]
    buah.sort(key=lambda item: len(item))
    print("Sort berdasarkan panjang kata:", buah)


def main() -> None:
    print("=== Contoh Lambda ===")
    contoh_lambda()

    print("\n=== Latihan Lambda ===")
    latihan_sort_panjang_kata()


if __name__ == "__main__":
    main()
