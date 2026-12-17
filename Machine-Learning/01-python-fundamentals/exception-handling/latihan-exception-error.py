while True:
    try:
        ask_angka = int(input('Masukan Angka: '))
        break
    except ValueError:
        print('Itu bukan angka')
    else:
        print('Jujur bener')
    finally:
        print('Okay Benar')