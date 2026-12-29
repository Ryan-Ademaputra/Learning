"""Perulangan (for, while) dan Kontrol Loop (break, continue)."""


def contoh_for_range(n: int) -> None:
    for i in range(n):
        print(i)


def contoh_for_string(teks: str) -> None:
    for karakter in teks:
        print(karakter)


def contoh_while(mulai: int, batas: int = 10) -> None:
    # while dipakai selama kondisinya bernilai True
    n = mulai
    while n < batas:
        print(f"Mari Berhitung {n}")
        n += 1


def contoh_kontrol_loop(n: int) -> None:
    for i in range(n):
        if i == n:
            break
        if i % 2 == 0:
            continue
        print(i)


def latihan_bilangan_ganjil(n: int) -> None:
    for i in range(n):
        if i % 2 == 1:
            print(i)


def latihan_hitung_while(mulai: int, batas: int = 100) -> None:
    n = mulai
    while n < batas:
        print(f"angka ke- {n}")
        n += 1


def main() -> None:
    print("=== Contoh For Loop ===")
    contoh_for_range(10)
    contoh_for_string("python")

    print("\n=== Contoh While Loop ===")
    contoh_while(0, batas=10)

    print("\n=== Contoh Kontrol Loop (break/continue) ===")
    contoh_kontrol_loop(20)

    print("\n=== Latihan For & While ===")
    latihan_bilangan_ganjil(20)
    latihan_hitung_while(90, batas=100)


if __name__ == "__main__":
    main()
