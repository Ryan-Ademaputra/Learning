"""Percabangan (Conditional Statements: if / elif / else)."""


def tentukan_grade(nilai: int) -> str:
    if nilai >= 85:
        return "A"
    if nilai >= 75:
        return "B"
    if nilai >= 65:
        return "C"
    return "D"


def kategori_umur(umur: int) -> str:
    if umur < 13:
        return "Anak - anak"
    if umur < 18:
        return "Remaja"
    return "Dewasa"


def main() -> None:
    # Contoh: cek grade nilai
    nilai = int(input("Berapa Nilai Kamu: "))
    print(f"Nilai kamu {tentukan_grade(nilai)}")

    # Latihan: cek kategori umur
    umur = int(input("Berapa umur kamu? "))
    print(f"Kamu {kategori_umur(umur)}")


if __name__ == "__main__":
    main()
