# Program cek nilai
def tentukan_grade(nilai: int) -> str:
    if nilai >= 85:
        return "A"
    if nilai >= 75:
        return "B"
    if nilai >= 65:
        return "C"
    return "D"

def main() -> None:
    nilai = int(input("Berapa Nilai Kamu: "))
    print(f"Nilai kamu {tentukan_grade(nilai)}")

if __name__ == "__main__":
    main()
