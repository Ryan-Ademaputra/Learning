# 01 - Python Fundamentals

Kumpulan latihan Python dasar, tersusun dalam 12 subfolder plus satu folder proyek akhir. Setiap folder berisi contoh (`*.py`) dan biasanya satu file latihan; beberapa folder juga punya dua file latihan yang isinya sama. Ini bukan satu aplikasi utuh, melainkan seri latihan dari sintaks dasar sampai proyek kecil.

## 📁 Struktur Project

| Folder | Isi | File utama |
|--------|-----|------------|
| `conditional-statements/` | Percabangan `if` berurutan | `conditional.py` (grade), `latihan-conditional-statements.py` (kategori umur) |
| `exception-handling/` | `try`/`except`/`else`/`finally` dan `raise` | `error-throw.py`, `exception-handling.py`, `latihan-exception-error.py` |
| `for-while-loops/` | Loop `for`/`while`, `break`, `continue` | `for.py`, `while.py`, `kontrol-loop.py`, `latihan-for-while-loops.py` |
| `funcations-parameters/` | Fungsi, parameter default, list | `function-and-parameters.py`, `latihan-function-parameters.py` |
| `lambda-functions/` | Fungsi `lambda` sebagai `key` sort | `lambda.py`, `latihan-lambda.py` |
| `modules-packages/` | Modul buatan sendiri dan modul bawaan | `create.py`, `module.py`, plus `__pycache__/` (bytecode otomatis) |
| `number-and-string/` | Operator angka dan metode string | `number.py`, `string.py`, `latihan-string-number.py` |
| `operators-expressions/` | Operator aritmatika, perbandingan, logika, assignment, membership | `operator.py`, `latihan-operator.py` |
| `proyek-akhir/` | Tiga latihan proyek kecil | `kalkulator_nilai.py`, `kopi_tracker.py`, folder `log_cleaner.py/` (`log_cleaner_mini.py`, `raw.log`, `clean.log`) |
| `python-syntax-identation/` | Sintaks dasar dan indentasi | `python-identation.py`, `latihan-identation.py` |
| `type-conversation/` | Konversi tipe (`int`, `float`, `str`, `bool`) | `type-conver.py`, `latihan-type-conver.py` |
| `variables-data-types/` | Variabel dan tipe data dasar | `variable-data.py`, `latihan-variable-data.py` |

Total 29 file `.py` (termasuk `log_cleaner_mini.py`) dan 2 file data (`raw.log`, `clean.log`). `__pycache__/` hanya berisi bytecode hasil kompilasi, bukan kode sumber.

## 🎯 Alur Belajar yang Disarankan

1. `python-syntax-identation/` → sintaks dan indentasi
2. `variables-data-types/` → variabel dan tipe data
3. `type-conversation/` → konversi tipe
4. `number-and-string/` → angka dan string
5. `operators-expressions/` → operator
6. `conditional-statements/` → percabangan
7. `for-while-loops/` → perulangan
8. `funcations-parameters/` → fungsi
9. `lambda-functions/` → lambda
10. `modules-packages/` → modul
11. `exception-handling/` → error dan validasi input
12. `proyek-akhir/` → merangkum semuanya dalam program kecil

## Cara Menjalankan

Masuk ke folder masing-masing, lalu jalankan file yang diinginkan, misalnya:

```bash
cd conditional-statements
python3 conditional.py
```

Sebagian program memakai `input()` dan menunggu kamu mengetik (`conditional.py`, `exception-handling.py`, `funcations-parameters`, `kalkulator_nilai.py`, `kopi_tracker.py`, `type-conversation`, dll.), jadi berjalan seperti program interaktif. Program yang tidak memakai input bisa langsung dijalankan.

Catatan untuk `proyek-akhir/log_cleaner.py/log_cleaner_mini.py`: path-nya relatif (`raw.log`, `clean.log`), jadi jalankan dari dalam folder itu:

```bash
cd proyek-akhir/log_cleaner.py
python3 log_cleaner_mini.py
```

## Catatan

- Nama folder `funcations-parameters` salah ketik dari "functions-parameters"; nama dipertahankan apa adanya.
- `proyek-akhir/log_cleaner.py` adalah folder, bukan file skrip. Skrip utamanya ada di `log_cleaner_mini.py`; `raw.log` adalah data contoh dan `clean.log` adalah hasilnya (menjalankan skrip akan menulis ulang `clean.log`).
- `variables-data-types/variable-data.py` dan `latihan-variable-data.py` berisi kode yang identik.
- `modules-packages/__pycache__/` berisi `module.cpython-314.pyc` dan `create.cpython-314.pyc` yang dibuat otomatis Python; bersifat regenerable dan bisa dihapus.
- Sebagian file latihan tidak memakai `if __name__ == "__main__"`, jadi kodenya langsung berjalan saat dijalankan atau diimpor.
- README versi lama di folder ini menyebut "Text Processing Service" dan file `A.1.1. string-constants.py` yang tidak ada; isi README ini menggantikan deskripsi tersebut agar sesuai dengan struktur sebenarnya.
