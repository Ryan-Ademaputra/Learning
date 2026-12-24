# Variabel dan Data Types

Folder ini berisi contoh deklarasi variabel dengan tipe data dasar dan pencetakan tipe datanya.

## File

| File | Fungsi |
|------|-------|
| `variable-data.py` | Contoh variabel `str`, `int`, `float`, `bool` dan `type()` |
| `latihan-variable-data.py` | Latihan dengan isi yang sama (salinan dari file di atas) |

## Penjelasan per file

Keduanya berisi kode yang identik:

- `nama = "Ryan Ademaputra"` → `string`
- `umur = 20` → `integer`
- `tinggi = 168.9` → `float`
- `aktif = True` → `boolean`
- Setiap variabel punya komentar tipe di sebelah kanan.
- `print(type(...))` mencetak tipe masing-masing. Output:

```
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

- Tidak ada `if __name__ == "__main__"`, jadi kode jalan langsung saat file dijalankan atau diimpor.

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 variable-data.py
python3 latihan-variable-data.py
```

## Catatan

- Isi kedua file sama persis; `latihan-variable-data.py` tampaknya merupakan salinan latihan.
- Nama variabel `tinggi` menyimpan angka float (sentimeter dalam contoh ini), bukan objek ukuran.
