# Modules dan Packages

Folder ini berisi contoh membuat modul sendiri serta memakai modul bawaan Python (`math`, `random`, `datetime`).

## File

| File | Fungsi |
|------|-------|
| `create.py` | Modul berisi satu fungsi `penjumlahan(a, b)` |
| `module.py` | Skrip contoh pemakaian modul bawaan dan impor dari `create.py` |
| `__pycache__/` | Folder bytecode otomatis yang dihasilkan Python (`module.cpython-314.pyc`, `create.cpython-314.pyc`) |

## Penjelasan per file

### `create.py`

- Hanya mendefinisikan `def penjumlahan(a, b): return a + b`.
- Tidak ada `print` atau `if __name__`, jadi file ini aman di-import tanpa menampilkan apa pun.

### `module.py`

- `import math` lalu `print(math.sqrt(16))` → `4.0`.
- `from random import randint` lalu `print(randint(1, 6))` → angka acak antara 1 dan 6.
- `import datetime as tanggal` lalu `print(tanggal.date.today())` → tanggal hari ini dalam format `YYYY-MM-DD`.
- `from create import penjumlahan` lalu `print(penjumlahan(1, 9))` → `10`.
- Contoh keluaran (tanpa bagian acak/tanggal):

```
4.0
6
2026-12-24
10
```

### `__pycache__/`

- Berisi file `.pyc` hasil kompilasi bytecode saat `module.py` dijalankan.
- Ini artefak otomatis dari Python, bukan sumber daya yang perlu ditulis manual; bisa dihapus dan akan dibuat ulang saat modul diimpor.

## Cara menjalankan

Dari dalam folder ini (supaya `from create import penjumlahan` ditemukan):

```bash
python3 module.py
```

## Catatan

- `module.py` memakai `create.py` di folder yang sama; Python mencari modul di direktori skrip yang dijalankan.
- Nama file `create.py` tidak mengandung kata "module", tapi berperan sebagai modul yang diimpor.
