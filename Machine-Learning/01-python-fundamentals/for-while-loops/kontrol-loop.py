def kontrol(n: int) -> None:
    for i in range (n):
        if i == n:
            break
        if i % 2 == 0:
            continue
        print(i)

def main() -> None:
    kontrol(20)

if __name__ == "__main__":
    main()