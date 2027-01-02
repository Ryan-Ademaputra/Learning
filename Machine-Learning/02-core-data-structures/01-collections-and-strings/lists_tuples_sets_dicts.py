"""Lists, Tuples, Sets & Dictionaries."""


from selectors import EpollSelector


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

def contoh_sets() -> None:
    # Create Sets (Duplikat otomatis hilang)
    set_kosong = set()
    tag_a = {"python", "ml", "ai", "ml", "data"}
    tag_b = {"ai", "llm", "nlp", "python"}
    print("Set kosong:", set_kosong, type(set_kosong))
    print("Tag A:", tag_a)
    print("Tag B:", tag_b)

    # Add and delete elemen
    tag_a.add("deep learning")
    tag_a.discard("Tidak ada")
    tag_a.remove("ml")
    print("Tag A setelah diubah:", tag_a)

    # Cek keanggotaan
    print("Apakah 'Ai' ada di tag a or b ", "ai" in tag_a, tag_b)

    # Operasi Himpunan
    print("Irisan (A & B):", tag_a & tag_b)
    print("Gabungan (A | B):", tag_a | tag_b)
    print("Selisih (A - B):", tag_a - tag_b)
    print("Beda Simetris (A ^ B):", tag_a ^ tag_b)

def latihan_sets() -> None:
    # soal 1
    kelas_ai = {"Ryan", "Budi", "Citra", "Ryan", "Dina", "Budi"}
    kelas_ml = {"Citra", "Dina", "Eko", "Fajar"}

    print("Kelas AI:", len(kelas_ai))
    print("Kelas ML:", len(kelas_ml))

    # Soal 2
    kelas_ai.add("Gita")
    kelas_ai.discard("Budi")

    # Soal 3
    print("Siswa yang mengikuti kedua kelas:", kelas_ai & kelas_ml)
    print("Siswa yang hanya ikut kelas AI", kelas_ml - kelas_ai)
    print("Siswa Gabungan tanpa duplikat", kelas_ai | kelas_ml)

    # Soal 4
    print("Apakah Ryan Ada di kelas ml", "Ryan" in kelas_ml)



# Dictionaries: {"k": "v"}
# Menyimpan pasangan key: value (untuk metadata, mapping, label, JSON)

def contoh_dictioneries() -> None:
    # Create dictioneries
    model = {
        "name": "resnet50",
        "epochs": 10,
        "accuracy": 0.89,
    }

    # Akses nilai (dengan get() supaya tidak KeyError)
    print("Nama model: ", model["name"])
    print("Loss:", model.get("loss", "belum dihitung"))

    # tambah key baru dan ubah nilai
    model["optimazier"] = "adam"
    model["accuracy"] = 0.92

    # hapus key
    model.pop("epochs")

    # cek key dan loop semua pasangan key: value
    print("ada key 'optimizer'", "optimizer" in model )
    for key, value in model.items():
        print(f"{key}: {value}")

def latihan_dictioneries() -> None:
    # create new dictionery
    mahasiswa = {
        "nama": "Ryan",
        "kampus": "Universitas Diponegoro",
        "semester": 4,
        "ipk": 3.90
    }

    # add new key
    mahasiswa["minat"] = "Artifical Engineer & Machine Learning"
    mahasiswa["ipk"] = 4.00

    # print items
    for key, value in mahasiswa.items():
        print(f"{key}: {value}")

    # acces value
    print("Beasiswa:", mahasiswa.get("Beasiswa", "Belum ada"))


# Latihan gabungan materi:

"""
  1. Tuple (Unpacking):
      • Pecah config menjadi nama_eks, epoch, dan ukuran_gambar.
      • Pecah ukuran_gambar menjadi lebar, tinggi.
  2. List (Manipulasi, Slicing & Statistik):
      • Tambahkan skor baru 93.4 ke belakang akurasi.
      • Hapus skor terendah 65.0 dari akurasi.
      • Buat list terurut dari terbesar ke terkecil, lalu ambil 3 skor tertinggi (top_3)
      pakai slicing.
      • Hitung rata-rata akurasi (sum / len), bulatkan 2 desimal dengan round(..., 2).
  3. Set (Analisis Label ML):
      • Ubah label_train dan label_test menjadi set (set_train, set_test).
      • Cari label yang ada di keduanya (label_cocok pakai &).
      • Cari label asing yang ada di set_test tapi tidak ada di set_train (label_asing
      pakai -). (Di dunia nyata ML, ini buat mendeteksi kelas baru yang belum pernah
      dipelajari model!)
  4. Dictionary (Rangkum Laporan Akhir):
      • Buat dict laporan berisi key:
          • "eksperimen" → nama_eks
          • "epoch" → epoch
          • "resolusi" → f"{lebar}x{tinggi}"
          • "top_3" → top_3
          • "rata_rata" → rata-rata akurasi
          • "label_cocok" → label_cocok
          • "label_asing" → label_asing
      • Tambahkan key "status": isi "Siap Deploy" jika rata-rata >= 85, selain itu
      "Perlu Tuning".
      • Gunakan .setdefault("catatan", "Tidak ada catatan").
      • Loop semua isi laporan pakai .items() dan cetak dengan rapi!
"""

def mini_project_eksperimen() -> None:
    # Tuple: konfigurasi tetap -> (Nama_eksperimen, jumlah_epoch, (lebar, tinggi))
    config = ("Eksperimen-01", 20, (224, 224))

    # List: Riwayat skor akurasi model (%)
    akurasi = [78.5, 84.0, 91.2, 65.0, 88.5]

    # List mentah yang akan diubah menjadi set: Label data latih vs data uji
    label_train = ["kucing", "anjing", "burung", "kucing", "ikan", "anjing"]
    label_test = ["kucing", "burung", "kelinci"]

    # Soal 1
    # pecah config dan ukuran_gambar
    nama_eks, epoch, ukuran_gambar = config
    lebar, tinggi = ukuran_gambar

    # soal 2
    # menambah dan menghapus skor
    akurasi.append(93.4)
    akurasi.remove(65.0)
    # mengurutkan skor
    akurasi.sort(reverse=True)
    # copy list
    new_akurasi = akurasi.copy()
    # mengambil 3 skor tertinggi
    top_3 = new_akurasi[0:3]
    # mengambil rata rata dari jumlah akurasi baru yang dibagi dengan "Berapa biji akurasi" lalu dibulatkan dengan 2
    rata_rata = round(sum(new_akurasi) / len(new_akurasi), 2)

    # soal 3
    # change & copy list > set
    set_train = set(label_train)
    set_test = set(label_test)
    # mencari label yang ada di keduanya
    label_cocok = set_train & set_test
    # mencari label yang ada di set_test tapi tidak ada di set_train
    label_asing = set_test -  set_train

    # soal 4
    # create dicstionary laporan akhir
    laporan_akhir = {
        "eksperimen": nama_eks,
        "epoch": epoch,
        "resolusi": f"{lebar}x{tinggi}",
        "top_3": top_3,
        "rata_rata": rata_rata,
        "label cocok": label_cocok,
        "label asing": label_asing,

    }
    # add key baru
    if rata_rata >= 85:
        laporan_akhir["Status"] = "Siap Deploy"
    else:
        laporan_akhir["Status"] = "Perlu Tuning"

    # set default
    laporan_akhir.setdefault("Catatan", "Tidak ada catatan")
    # looping isi dari dictionary
    for key, value in laporan_akhir.items():
        print(f"{key}: {value}")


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

    print("\n=== Latihan Sets ===")
    latihan_sets()

    print("\n=== Dictioneries Methods ===")
    contoh_dictioneries()

    print("\n=== Latihan Dictioneries")
    latihan_dictioneries()

    print("\n=== Project gabungan dari materi list, tuples, sets, dicts")
    mini_project_eksperimen()


if __name__ == "__main__":
    main()
