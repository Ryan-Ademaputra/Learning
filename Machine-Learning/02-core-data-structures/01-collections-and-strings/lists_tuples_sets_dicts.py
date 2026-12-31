"""Lists, Tuples, Sets & Dictionaries."""


def contoh_list_slicing() -> None:
    """List [1, 2, 3] — data berurutan yang bisa ditambah/diubah (mutable)."""
    bilangan = [2, 4, 5, 6, 7, 8]

    depan = bilangan[0]
    belakang = bilangan[-1]
    batasan = bilangan[1:3]
    elemen_awal = bilangan[:2]
    elemen_akhir = bilangan[-3:]
    terbalik = bilangan[::-1]

    print("Bilangan:", bilangan)
    print("Elemen depan:", depan)
    print("Elemen belakang:", belakang)
    print("Elemen batasan [1:3]:", batasan)
    print("Elemen awal [:2]:", elemen_awal)
    print("Elemen akhir [-3:]:", elemen_akhir)
    print("Bilangan dibalik:", terbalik)


def latihan_list_indexing_slicing() -> None:
    """Latihan 1-8 indexing & slicing pada list hari."""
    hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]

    elemen_pertama = hari[0]
    elemen_akhir = hari[-1]
    elemen_ketiga = hari[2]
    hari_kerja = hari[:5]
    weekend = hari[-2:]
    tengah_minggu = hari[2:5]
    loncat = hari[::2]
    dibalik = hari[::-1]

    print("Soal 1 (pertama):", elemen_pertama)
    print("Soal 2 (terakhir):", elemen_akhir)
    print("Soal 3 (ke-3):", elemen_ketiga)
    print("Soal 4 (hari kerja):", hari_kerja)
    print("Soal 5 (weekend):", weekend)
    print("Soal 6 (tengah minggu):", tengah_minggu)
    print("Soal 7 (loncat 2):", loncat)
    print("Soal 8 (dibalik):", dibalik)


def contoh_list_methods() -> None:
    """Menambah, menghapus, mengurutkan, menyalin, dan fungsi bawaan list."""
    nilai = [10, 20, 40, 60, 80]

    # Menambah elemen di akhir
    nilai.append(90)
    print("Setelah append(90):", nilai)

    # Menghapus elemen di index ke-4
    nilai.pop(4)
    print("Setelah pop(4):", nilai)

    # Mengurutkan dari terbesar ke terkecil
    rata_rata = [10, 6, 4, 2, 8]
    rata_rata.sort(reverse=True)
    print("Urut terbesar ke terkecil:", rata_rata)

    # Membuat salinan baru
    salinan_rata_rata = rata_rata.copy()
    print("Salinan:", salinan_rata_rata)

    # Cek keanggotaan (x in a)
    print("Apakah 8 ada di rata_rata?", 8 in rata_rata)
    print("Apakah 99 ada di rata_rata?", 99 in rata_rata)

    # Fungsi bawaan untuk list
    print("Jumlah elemen (len):", len(rata_rata))
    print("Total (sum):", sum(rata_rata))
    print("Terkecil (min):", min(rata_rata))
    print("Terbesar (max):", max(rata_rata))
    print("List baru terurut naik (sorted):", sorted(rata_rata))

# Tuples: (1, 2, 3)
# Data tetap yang tidak boleh diubah (immutable)

def contoh_tuples() -> None:
    # Create tuple
    dimensi = (1920, 1080)
    satu_elemen = (42, )
    print("Dimensi", dimensi)
    print("Satu elemen", satu_elemen, type(satu_elemen))

    # Indexing slicing
    warna = ("Merah", "Hijau", "Biru",)
    print("Index 0", warna[0])
    print("Index 1", warna[1])
    print("Index 2", warna[2])
    print("Index -1", warna[-1])
    print("Slicing [:2]", warna[:2])

    # Unpacking
    lebar, tinggi = dimensi
    print("Lebar & Tinggi:", lebar, tinggi)

    # Dua method bawaan tuple
    print("Jumlah 'merah':", warna.count("Merah"))
    print("index 'biru':", warna.index("Biru"))

    # Fungsi bawaan & cek keanggotaan
    print("Panjang tuple:", len(warna))
    print("Apakah hijau ada ?", "hijau" in warna)

def latihan_tuples() -> None:
    info_gambar = ("Ryan.jpg", 1920, 1080, "RGB")
    nilai_uji = (80, 90, 80, 75, 80)
    print("Info gambar:", info_gambar)
    print("Info nilai uji", nilai_uji)

    # Soal 1
    nilai = (100, )
    print("nilai", nilai, type(nilai))

    # Soal 2
    nama_file, lebar, tinggi, mode = info_gambar
    print("Info Gambar:", nama_file, lebar, tinggi, mode)

    # Soal 3
    total_pixel = lebar * tinggi
    print(f"{nama_file}, ({mode}), -> {lebar}x{tinggi} = {total_pixel} pixel")

    # Soal 4
    print("Info nilai '80'", nilai_uji.count(80))
    print("Info nilai '75'", nilai_uji.index(75))

# Sets: {1, 2, 3}
# Menyimpan anggota unik dan cek keanggotaan cepat melalui `in`

# Dictionaries: {"k": "v"}
# Menyimpan pasangan key: value (untuk metadata, mapping, label, JSON)

def main() -> None:
    print("=== Contoh List Slicing ===")
    contoh_list_slicing()

    print("\n=== Latihan List Indexing & Slicing ===")
    latihan_list_indexing_slicing()

    print("\n=== List Methods ===")
    contoh_list_methods()

    print("\n=== Tuples Methods ===")
    contoh_tuples()

    print("\n=== Latihan Tuples ===")
    latihan_tuples()

    print("\n=== Sets Methods ===")
    contoh_sets()


if __name__ == "__main__":
    main()
