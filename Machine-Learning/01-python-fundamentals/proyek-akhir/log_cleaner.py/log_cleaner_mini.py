from pathlib import Path
def baca_log(path: str) -> list[str]:
    try:
        with open(path, "r") as file:
            return file.readlines()
    except FileNotFoundError:
        print(f"File '{path}' tidak ada")
        return[]


def clean_text(baris_mentah: list[str]) -> list[str]:
    hasil = []
    for baris in baris_mentah:
        bersih = baris.strip()
        if bersih:
            hasil.append(bersih)
    return hasil

data_mentah = baca_log("raw.log")
data_bersih = clean_text(data_mentah)

print(data_bersih)

level_valid = {"INFO", "WARN", "WARNING", "ERROR"}

def validation_format(baris_list: list[str]) -> list[str]:
    valid = []
    for baris in baris_list:
        bagian = baris.split("|")
        if len(bagian) != 3:
            continue
        
        waktu, level, pesan = (p.strip() for p in bagian)
        if not waktu or not pesan:
            continue
        if level.upper() not in level_valid:
            continue
        valid.append(f"{waktu} | {level.upper()} | {pesan}")
    return valid

def delete_duplicate(baris_list: list[str]) -> list[str]:
    sudah_ada: set[str] = set()
    unik: list[str] = []

    for baris in baris_list:
        if baris not in sudah_ada:
            sudah_ada.add(baris)
            unik.append(baris)
    
    return unik

def save_clean_log(path: str, baris_list: list[str]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)

    konten = "\n".join(baris_list) + ("\n" if baris_list else "")
    target.write_text(konten, encoding="utf-8")

def main() -> None:
    data_mentah = baca_log("raw.log")
    data_bersih = clean_text(data_mentah)
    data_valid = validation_format(data_bersih)
    data_unik = delete_duplicate(data_valid)
    save_clean_log("clean.log", data_unik)

    for baris in data_unik:
        print(baris)

if __name__ == "__main__":
    main()