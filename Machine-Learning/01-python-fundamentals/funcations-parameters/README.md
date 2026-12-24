# Fungsi dan Parameter

Folder ini berisi contoh definisi fungsi, parameter default, serta latihan yang memakai fungsi untuk menghitung luas lingkaran dan rata-rata.

> Catatan penamaan: nama folder `funcations-parameters` salah ketik dari "functions-parameters"; isi folder tetap valid.

## File

| File | Fungsi |
|------|-------|
| `function-and-parameters.py` | Fungsi dengan parameter default (`sapa`) dan fungsi dengan list (`jumlah`), plus program mengumpulkan nilai |
| `latihan-function-parameters.py` | Latihan fungsi `luas` dan `rata` dipakai di program utama |

## Penjelasan per file

### `function-and-parameters.py`

- `sapa(n: str, x='Hallo') -> None` mencetak `{n}, {x}`. Parameter `x` punya nilai default, sehingga bisa dipanggil dengan satu argumen.
- `jumlah(n: list) -> int` mengembalikan `sum(n)`.
- `main()` alurnya:
  1. meminta nama (`SIapa Nama kamu `) lalu memanggil `sapa(name)`.
  2. meminta jumlah data dalam loop `while True`: jika `<= 0` mencetak `Harus lebih dari 0` dan `continue`; jika bukan angka `except ValueError` mencetak `Masukan Angka`; jika valid `break`.
  3. mengumpulkan sejumlah nilai itu di list `nilai`, dengan loop tambahan yang meminta angka satu per satu dan meminta ulang jika `ValueError`.
  4. mencetak `Nilai yang dimasukan: {nilai}` dan `Total: {jumlah(nilai)}`.
- Program ini menunggu input berulang sampai semua valid; tidak ada batas atas jumlah data.

### `latihan-function-parameters.py`

- `luas(x: int) -> int` mengembalikan `3.14 * x * x`. Anotasi `int` tidak mengunci input; `main` mengirim `float`, jadi hasilnya juga `float`.
- `rata(y: int) -> int` mengembalikan `sum(y) / len(y)` (hasil pembagian biasa, berupa `float`).
- `main()`:
  1. meminta radius (`Masukan nilai luas lingkaran `) sebagai `float`, lalu mencetak `Luas lingkaran {hasil_luas}`.
  2. meminta jumlah data (`Masukan nilai rata rata `) sebagai `int`, lalu meminta itu banyak nilai `float` dan menyimpannya di list `angka`.
  3. mencetak `Rata-rata {hasil_rata}` dan `Hasil {hasil_luas * 2}`.
- Tidak ada validasi input; nilai non-angka akan memicu `ValueError`.

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 function-and-parameters.py
python3 latihan-function-parameters.py
```

## Catatan

- Nama folder `funcations-parameters` adalah typo dari "functions-parameters".
- `latihan-function-parameters.py` tidak memakai `if __name__` untuk fungsi `luas`/`rata`; `main()` hanya jalan di bawah blok `if __name__ == "__main__"`.
