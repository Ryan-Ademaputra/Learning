# Proyek Akhir

Folder ini berisi tiga latihan proyek kecil: kalkulator nilai, tracker pembelian kopi, dan alat pembersih log. Perlu dicatat bahwa `log_cleaner.py` sebenarnya adalah folder, bukan file skrip.

## File

| Path | Jenis | Fungsi |
|------|-------|--------|
| `kalkulator_nilai.py` | File skrip | Menghitung rata-rata nilai beberapa mata kuliah |
| `kopi_tracker.py` | File skrip | Menghitung total dan rata-rata harga item kopi |
| `log_cleaner.py/` | Folder | Alat pembersih log beserta data contohnya |
| `log_cleaner.py/log_cleaner_mini.py` | File skrip | Skrip utama pembersihan log |
| `log_cleaner.py/raw.log` | Data | Log mentah contoh |
| `log_cleaner.py/clean.log` | Data | Hasil bersih log (dihasilkan skrip) |

## Penjelasan per file

### `kalkulator_nilai.py`

- Docstring di bagian atas merinci rencana 5 langkah: minta jumlah mata kuliah dengan `try/except`, loop input nilai, fungsi `rata_rata(nilai)` dan `grade(rata)` dengan `if/elif/else`, cetak nilai di atas rata-rata dengan list comprehension, lalu tampilkan dengan f-string.
- Eksekusi nyata:
  1. `while True` membaca jumlah mata kuliah; jika `<= 0` mencetak `Jumlah Harus Lebih dari 0` dan `continue`; jika bukan angka `except ValueError` mencetak `Harus Berupa Angka`; `finally` selalu mencetak `Good!`.
  2. Loop `for i in range(user)` meminta nilai tiap mata kuliah dan menambahkannya ke `ask_nilai`, dengan ulangan bila `ValueError`.
  3. `rata_rata(nilai)` mengembalikan `0` jika list kosong, selain itu `sum(nilai) / len(nilai)`.
  4. Mencetak `Rata-rata: {rata_rata(ask_nilai): .2f}` — format `: .2f` memakai spasi sebagai penanda pemisah tanda, sehingga ada spasi tambahan setelah titik dua (contoh: `Rata-rata:  85.00`).
- Fungsi `grade` dan pencetakan nilai di atas rata-rata (list comprehension) belum diimplementasikan; docstring masih mendeskripsikan rencana tersebut.

### `kopi_tracker.py`

- `hitung_total(items: list[dict]) -> int` menjumlahkan `item["harga"]` lewat generator expression.
- `hitung_rata_rata(items: list[dict]) -> float` mengembalikan `0` jika list kosong, selain itu total / jumlah item.
- `kumpulan_item() -> list[dict]`: loop sampai input `selesai` (case-insensitive, setelah `.strip()`); setiap iterasi meminta harga dan jika `ValueError` mencetak `Harga harus berupa angka.` lalu `continue` (item tidak ditambahkan).
- `main()`: mencetak header `---- Program Kopi ----`, memanggil `kumpulan_item()`, lalu mencetak rata-rata dan total dengan format ribuan dan 2 desimal, misalnya `Rp1,250.00`.

### `log_cleaner.py/` (folder)

- `log_cleaner_mini.py` berisi fungsi:
  - `baca_log(path)` → membaca semua baris; jika file tidak ada, mencetak pesan dan mengembalikan list kosong.
  - `clean_text(baris_mentah)` → memotong spasi tepi tiap baris dan membuang baris kosong.
  - `validation_format(baris_list)` → memisahkan baris dengan `|`; hanya menerima tepat 3 bagian dengan `waktu` dan `pesan` tidak kosong serta `level` yang ada di `INFO`, `WARN`, `WARNING`, `ERROR` (di-uppercase). Baris valid ditulis ulang dengan format `waktu | LEVEL | pesan`.
  - `delete_duplicate(baris_list)` → menghapus duplikat tanpa mengubah urutan (pakai `set` untuk pengecekan).
  - `save_clean_log(path, baris_list)` → membuat direktori tujuan bila perlu, menulis baris-baris tersebut diikuti baris baru bila ada isi.
  - `main()` → pipeline: baca `raw.log`, bersihkan, validasi, hapus duplikat, simpan ke `clean.log`, lalu mencetak baris yang tersisa.
- Ada juga `print(data_bersih)` di level modul sebelum definisi fungsi, sehingga saat skrip dijalankan ia mencetak list baris bersih awal.
- `raw.log` berisi 6 baris tidak kosong: login INFO, baris dengan indentasi dan level `error` kecil, duplikat `ERROR`, baris rusak tanpa format, `warning`, dan `INFO` dengan pesan ber-spasi. Ada juga baris kosong di tengah.
- `clean.log` berisi 4 baris hasil bersih: baris rusak dibuang, `error` dinormalkan jadi `ERROR`, `warning` jadi `WARNING`, dan duplikat `Gagal konek database` digabung.

## Cara menjalankan

Dari dalam folder `proyek-akhir`:

```bash
python3 kalkulator_nilai.py
python3 kopi_tracker.py
cd log_cleaner.py && python3 log_cleaner_mini.py
```

## Catatan

- `log_cleaner_mini.py` memakai path relatif `raw.log` dan `clean.log`, jadi harus dijalankan dari dalam folder `log_cleaner.py/`; menjalankannya dari luar akan memicu pesan `File 'raw.log' tidak ada`.
- Menjalankan skrip log akan menulis ulang `clean.log`; file contoh `clean.log` saat ini adalah hasil dari `raw.log` tersebut.
- `kalkulator_nilai.py` memakai variabel `user` setelah loop; ini aman karena loop hanya selesai lewat `break` setelah `user` bernilai integer valid.
