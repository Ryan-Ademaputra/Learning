"""Operator Aritmatika, Perbandingan, Logika, Penugasan, dan Keanggotaan."""


def contoh_operators() -> None:
    # Aritmatika
    a = 1 + 2
    b = 1 - 2
    c = 1 * 2
    d = 2 / 1
    e = 2 // 1
    f = 1 % 2
    g = 5 ** 2

    # Perbandingan
    h = 1 == 2
    i = 1 != 2
    j = 1 > 2
    k = 1 < 2
    l = 1 >= 2
    m = 1 <= 2

    # Logika
    print("=" * 15)
    print("Logika")
    print("=" * 15)
    print("IYA IYA" if (1 > 2 and 2 < 1) else "NGGA NGGA")
    print("IYA IYA" if (1 > 2 or 2 < 1) else "NGGA NGGA")
    print("IYA IYA" if (1 > 2 and not (2 == 1)) else "NGGA NGGA")

    # Penugasan
    n = 1
    o = 0
    o += 1
    p = 0
    p -= 1
    q = 0
    q *= 1
    r = 0
    r /= 2

    # Keanggotaan
    s = (1, 2, 3)
    t = (1, 2, 3)
    u = (1, 2, 3)

    print("=" * 15)
    print("Aritmatika")
    print("=" * 15)
    for val in (a, b, c, d, e, f, g):
        print(val)

    print("=" * 15)
    print("Perbandingan")
    print("=" * 15)
    for val in (h, i, j, k, l, m):
        print(val)

    print("=" * 15)
    print("Penugasan")
    print("=" * 15)
    for val in (n, o, p, q, r):
        print(val)

    print("=" * 15)
    print("Keanggotaan")
    print("=" * 15)
    print("4 in s:", 4 in s)
    print("2 not in t:", 2 not in t)
    print("u:", u)


def latihan_cek_ganjil() -> None:
    a = 17
    b = 10

    print("\n" + "=" * 18)
    print("Program cek ganjil")
    print("=" * 18)

    if a % 2 == 1 and (a > b):
        print("17 adalah ganjil dan lebih besar dari 10")
    else:
        print("17 tidak memenuhi salah satu syarat")


def main() -> None:
    contoh_operators()
    latihan_cek_ganjil()


if __name__ == "__main__":
    main()
