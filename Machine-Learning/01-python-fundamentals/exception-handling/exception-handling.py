def bagi_sepuluh(x: int) -> float:
    return 10 / x

def main() -> None:
    try:
        x = int(input("Input Angka: "))
        hasil = bagi_sepuluh(x)
    except ValueError:
        print("Itu bukan angka")
    except ZeroDivisionError:
        print("Tidak bisa dibagi 0")
    else:
        print(f"Hasil: {hasil}")
        print("Tidak ada error")
    finally:
        print("selesai")

if __name__ == "__main__":
    main()