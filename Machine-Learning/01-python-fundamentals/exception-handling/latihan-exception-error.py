def main() -> None:
    while True:
        try:
            angka = int(input('Masukan Angka: '))
            break
        except ValueError:
            print("Itu bukan angka, coba cek lagi")
        else:
            print (f"Benar, angka yang dimasukan: {angka}")
            break
        finally:
            print ('Okay Benar')

if __name__ == "__main__":
    main()

