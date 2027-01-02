# String Manipulation


def judul_bagian(judul: str) -> None:
    print(f"\n{'=' * 45}")
    print(f"{judul}")
    print(f"{'=' * 45}")


def output(label: str, nilai: object) -> None:
    print(f"{label:<18}: {nilai}")


def sifat_string_indexing_slicing() -> None:
    teks = "Machine Learning"

    output("Teks Asli", teks)
    output("Teks pertama", teks[0])
    output("Teks akhir", teks[-1])

    output("Slicing", teks[:7])
    output("Slicing", teks[8:])

    output("Loncat 2", teks[::2])
    output("Dibalik", teks[::-1])

    output("Menghitung Teks", len(teks))


def main() -> None:
    judul_bagian("1. Materi String, Indexing, Slicing")
    sifat_string_indexing_slicing()


if __name__ == "__main__":
    main()
