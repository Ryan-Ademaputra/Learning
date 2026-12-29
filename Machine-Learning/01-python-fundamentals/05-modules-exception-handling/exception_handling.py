"""Penanganan Error (try/except/else/finally) dan Melempar Error (raise)."""


def bagi_sepuluh(x: int) -> float:
    return 10 / x


def cek_umur(umur: int) -> int:
    if umur < 0:
        raise ValueError("Umur tidak boleh negatif")
    return umur


def contoh_try_except() -> None:
    try:
        x = int(input("Input angka untuk membagi 10: "))
        hasil = bagi_sepuluh(x)
    except ValueError:
        print("Itu bukan angka")
    except ZeroDivisionError:
        print("Tidak bisa dibagi 0")
    else:
        print(f"Hasil: {hasil}")
        print("Tidak ada error")
    finally:
        print("Selesai")


def contoh_raise_error() -> None:
    try:
        umur = int(input("Berapa umur kamu: "))
        print(f"Kamu berumur {cek_umur(umur)}")
    except ValueError as err:
        print(f"Error: {err}")


def latihan_validasi_input() -> None:
    while True:
        try:
            angka = int(input("Masukan angka: "))
        except ValueError:
            print("Itu bukan angka, coba cek lagi")
        else:
            print(f"Benar, angka yang dimasukan: {angka}")
            break
        finally:
            print("Proses pengecekan selesai")


def main() -> None:
    print("=== Contoh Try / Except / Else / Finally ===")
    contoh_try_except()

    print("\n=== Contoh Raise ValueError ===")
    contoh_raise_error()

    print("\n=== Latihan Validasi Input ===")
    latihan_validasi_input()


if __name__ == "__main__":
    main()
