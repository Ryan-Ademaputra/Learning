def hitung_total(items: list[dict]) -> int:
    return sum(item["harga"] for item in items)

def hitung_rata_rata(items: list[dict]) -> float:
    if not items:
        return 0
    return hitung_total(items) / len(items)

def kumpulan_item() -> list[dict]:
    items = []
    while True:
        nama = input("| Masukan Item || Selesai |").strip()
        if nama.lower() == "selesai":
            break

        try:
            harga = int(input("Input Angka: "))
        except ValueError:
            print("Harga harus berupa angka.")
            continue

        items.append({"nama": nama, "harga": harga})
    return items

def main() -> None:
    print("=" * 25)
    print("---- Program Kopi ----")
    print("=" * 25)

    items = kumpulan_item()

    print(f"Rata-rata: Rp{hitung_rata_rata(items):,.2f}")
    print(f"Total: Rp{hitung_total(items):,}")

if __name__ == "__main__":
    main()
