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


def case_whitespace_cleaning() -> None:
    raw = "     Hello Ai and ML Enginner!    \n"

    output("Hapus spasi, tab, strip kiri & kanan", raw.strip())
    output("Hapus sisi kiri", raw.lstrip())
    output("Hapus sisi kanan", raw.rstrip())

    judul_kotor = "###Judul###"
    output("Hapus tanda #", judul_kotor.strip("#"))

    teks_kotor = "PyThOn tiga"
    output("Lower", teks_kotor.lower())
    output("Upper", teks_kotor.upper())
    output("Kapital tiap awal kalimat saja", teks_kotor.title())
    output("Kapital awal kalimat", teks_kotor.capitalize())

    new_teks = f"{teks_kotor.lower()} {judul_kotor.strip('#')} {raw.strip()}"
    output("Gabungan teks_kotor, judul kotor, raw tapi versi bersih", new_teks.strip())


def search_cekPola_replace() -> None:
    kalimat = "Belajar Python untuk Machine Learning dan Python AI"


def split_Join() -> None:
    pass


def string_formatting() -> None:
    pass


def main() -> None:
    judul_bagian("1. Materi String, Indexing, Slicing")
    sifat_string_indexing_slicing()

    judul_bagian("2. Materi Case Whitespace Cleaning")
    case_whitespace_cleaning()


if __name__ == "__main__":
    main()
