# Latihan 1
def loop(n: int) -> None:
    for i in range (n):
        if i % 2 == 1:
            print(i)

def hitung(n: int) -> None:
    while n < 100:
        print(f"angka ke- {n}")
        n += 1

def main() -> None:
    loop(20)
    hitung(10)

if __name__ == "__main__":
    main()
