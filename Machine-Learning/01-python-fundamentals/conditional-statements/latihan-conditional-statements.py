# program cek kategori umut
def kategori_umur(umur: int) -> str:
    if umur < 13:
        return "Anak - anak"
    if umur < 18:
        return "Remaja"
    return "Dewasa"

def main() -> None:
    umur = int(input("Berapa umur kamu? "))
    print(f"Kamu {kategori_umur(umur)}")

if __name__ == "__main__":
    main()