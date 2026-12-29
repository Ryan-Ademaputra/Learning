# 01 - Python Fundamentals

Status: Completed

Kumpulan materi, latihan, dan mini-proyek Python dasar yang diringkas ke dalam **6 folder** agar rapi dan mudah diikuti. Setiap folder materi mencakup 2 topik berpasangan dengan 2 file `.py` (masing-masing berisi contoh dan latihan).

## Struktur Folder

| Folder | Materi | File |
|--------|--------|------|
| `01-syntax-variables-data-types/` | Sintaks, indentasi, variabel, angka & string | `syntax_and_variables.py`, `numbers_and_strings.py` |
| `02-type-conversion-operators/` | Konversi tipe data & operator | `type_conversion.py`, `operators.py` |
| `03-conditionals-loops/` | Percabangan (`if`/`elif`/`else`) & perulangan (`for`/`while`) | `conditionals.py`, `loops.py` |
| `04-functions-lambda/` | Fungsi, parameter & fungsi `lambda` | `functions.py`, `lambda_functions.py` |
| `05-modules-exception-handling/` | Modul bawaan/lokal & penanganan error (`try`/`except`/`raise`) | `modules_packages.py`, `exception_handling.py` |
| `06-proyek-akhir/` | Tiga mini-proyek rangkuman Modul 1 | `kalkulator_nilai.py`, `kopi_tracker.py`, `log_cleaner/` (`log_cleaner_mini.py`, `raw.log`, `clean.log`) |

## Alur Belajar

1. `01-syntax-variables-data-types/` → sintaks dasar, variabel, tipe data, angka & string
2. `02-type-conversion-operators/` → konversi tipe data & operator
3. `03-conditionals-loops/` → percabangan & perulangan
4. `04-functions-lambda/` → fungsi & lambda
5. `05-modules-exception-handling/` → modul & penanganan error
6. `06-proyek-akhir/` → rangkuman dalam mini-proyek

## Cara Menjalankan

Masuk ke folder yang diinginkan lalu jalankan filenya dengan Python 3, misalnya:

```bash
cd 03-conditionals-loops
python3 conditionals.py
```

Khusus untuk `06-proyek-akhir/log_cleaner/log_cleaner_mini.py`, jalankan dari dalam folder `log_cleaner/` karena membaca `raw.log` dan menulis `clean.log` dengan path relatif:

```bash
cd 06-proyek-akhir/log_cleaner
python3 log_cleaner_mini.py
```

> Sebagian skrip bersifat interaktif karena memakai `input()`.
