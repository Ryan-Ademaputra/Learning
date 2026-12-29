"""Fungsi, Parameter Default, dan Nilai Kembalian (Return)."""


def sapa(nama: str, salam: str = "Hallo") -> None:
    print(f"{nama}, {salam}")


def jumlah(daftar_nilai: list[int]) -> int:
    return sum(daftar_nilai)


def luas_lingkaran(jari_jari: float) -> float:
    return 3.14 * jari_jari * jari_jari


def rata_rata(daftar_angka: list[float]) -> float:
    if not daftar_angka:
        return 0.0
    return sum(daftar_angka) / len(daftar_angka)


def demo_sapa_dan_jumlah() -> None:
    name = input("Siapa nama kamu? ")
    sapa(name)

    while True:
        try:
            jumlah_data = int(input("Masukan jumlah nilai: "))
            if jumlah_data <= 0:
                print("Harus lebih dari 0")
                continue
            break
        except ValueError:
            print("Masukan angka")

    nilai: list[int] = []
    for _ in range(jumlah_data):
        while True:
            try:
                nilai_input = int(input("Masukan nilai: "))
                nilai.append(nilai_input)
                break
            except ValueError:
                print("Masukan angka")

    print("Nilai yang dimasukan:", nilai)
    print("Total:", jumlah(nilai))


def latihan_luas_dan_rata_rata() -> None:
    r = float(input("Masukan jari-jari lingkaran: "))
    hasil_luas = luas_lingkaran(r)
    print("Luas lingkaran:", hasil_luas)

    x = int(input("Berapa banyak angka untuk rata-rata? "))
    angka: list[float] = []
    for i in range(x):
        angka.append(float(input(f"Masukan nilai ke-{i + 1}: ")))
    hasil_rata = rata_rata(angka)
    print("Rata-rata:", hasil_rata)
    print("Hasil 2x luas:", hasil_luas * 2)


def main() -> None:
    print("=== Contoh Fungsi & Parameter ===")
    demo_sapa_dan_jumlah()

    print("\n=== Latihan Luas Lingkaran & Rata-rata ===")
    latihan_luas_dan_rata_rata()


if __name__ == "__main__":
    main()
