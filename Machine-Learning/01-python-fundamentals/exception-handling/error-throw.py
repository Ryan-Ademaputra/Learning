def cek_umur(umur: int) -> str:
    if umur < 0:
        raise ValueError('Umur tidak boleh negative')
    return umur

def main() -> None:
    umur = int(input("Berapa umur kamu: "))
    print(f"Kamu berumur {cek_umur(umur)}")

if __name__ == "__main__":
    main()