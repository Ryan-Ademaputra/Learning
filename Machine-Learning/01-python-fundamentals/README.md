# 01 - Python Fundamentals

Kumpulan latihan dasar Python yang berfokus pada **text processing service**, 
mulai dari eksplorasi string constants hingga studi kasus password checker.

## 📁 Struktur Project


## 🎯 Tujuan Pembelajaran

Setelah menyelesaikan modul ini, diharapkan mampu:

- Memahami dan menggunakan modul `string` bawaan Python
- Mengenali berbagai konstanta string (letters, digits, punctuation, dll)
- Menerapkan logika kondisional (`if/elif/else`) untuk validasi input
- Menggunakan `any()` dan generator expression untuk pengecekan karakter
- Menghitung skor sederhana berdasarkan aturan bisnis
- Menampilkan output rapi menggunakan f-string

---

## 📚 Bagian A — Text Processing Service

### A.1. String Constants

File: `A.1.1. string-constants.py`

Eksplorasi konstanta bawaan modul `string` di Python 3:

| Konstanta | Deskripsi | Contoh Isi |
|-----------|-----------|------------|
| `string.ascii_letters` | Gabungan huruf kecil & besar | `abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ` |
| `string.ascii_uppercase` | Huruf besar A–Z | `ABCDEFGHIJKLMNOPQRSTUVWXYZ` |
| `string.ascii_lowercase` | Huruf kecil a–z | `abcdefghijklmnopqrstuvwxyz` |
| `string.punctuation` | Karakter simbol | ``!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~`` |
| `string.digits` | Angka 0–9 | `0123456789` |
| `string.hexdigits` | Digit heksadesimal | `0123456789abcdefABCDEF` |
| `string.octdigits` | Digit oktal | `01234567` |
| `string.printable` | Semua karakter printable | gabungan huruf, angka, simbol, whitespace |
| `string.whitespace` | Karakter spasi | `' \t\n\r\x0b\x0c'` |

> ⚠️ **Catatan Python 3:** `string.uppercase` dan `string.lowercase` sudah **dihapus**. 
> Gunakan `string.ascii_uppercase` dan `string.ascii_lowercase` sebagai gantinya.

### Cara Menjalankan

```bash
python "A. text-processing-service/A.1. string-constants/A.1.1. string-constants.py"