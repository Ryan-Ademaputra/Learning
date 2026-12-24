# Exception Handling

Folder ini berisi contoh penanganan error dan penanganan input yang salah, termasuk penggunaan `try` / `except` / `else` / `finally`.

## File

| File | Fungsi |
|------|-------|
| `error-throw.py` | Menciptakan error sendiri dengan `raise ValueError` |
| `exception-handling.py` | Contoh `try` / `except` / `else` / `finally` pada pembagian 10 / x |
| `latihan-exception-error.py` | Latihan loop yang meminta angka sampai valid |

## Penjelasan per file

### `error-throw.py`

- `cek_umur(umur: int) -> str` memeriksa `umur < 0`; jika benar, `raise ValueError('Umur tidak boleh negative')`, jika tidak mengembalikan `umur`.
- `main()` membaca umur, lalu mencetak `Kamu berumur {cek_umur(umur)}`.
- Kesalahan sengaja tidak ditangkap: dengan input `-5`, program berhenti dengan traceback `ValueError: Umur tidak boleh negative`.
- File ini menunjukkan cara "melempar" error, bukan cara menangkapnya.

### `exception-handling.py`

- `bagi_sepuluh(x: int) -> float` mengembalikan `10 / x`.
- `main()`:
  - membaca `Input Angka: ` dan mengonversi ke `int` di dalam `try`
  - `except ValueError` → mencetak `Itu bukan angka` (input bukan angka)
  - `except ZeroDivisionError` → mencetak `Tidak bisa dibagi 0` (input `0`)
  - `else` → hanya dijalankan jika tidak ada error: mencetak `Hasil: {hasil}` lalu `Tidak ada error`
  - `finally` → selalu mencetak `selesai`, baik suku maupun gagal
- Contoh input `0`: `Tidak bisa dibagi 0` lalu `selesai`.

### `latihan-exception-error.py`

- `main()` memakai `while True`:
  - `try`: membaca `Masukan Angka: ` sebagai `int`; jika berhasil `break`
  - `except ValueError`: mencetak `Itu bukan angka, coba cek lagi` dan loop berlanjut
  - `else`: mencetak `Benar, angka yang dimasukan: {angka}` lalu `break`
  - `finally`: mencetak `Okay Benar` di setiap iterasi, termasuk setelah input valid
- Karena `finally` jalan selalu, pesan `Okay Benar` muncul meskipun input yang dimaksud adalah input yang salah.

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 error-throw.py
python3 exception-handling.py
python3 latihan-exception-error.py
```

## Catatan

- `error-throw.py` sengaja tidak memakai `try/except`, jadi error-nya terlihat sebagai traceback.
- Di `latihan-exception-error.py`, `finally` ditulis setelah `else`; urutan itu tetap sah dan `finally` tetap dijalankan setiap putaran.
