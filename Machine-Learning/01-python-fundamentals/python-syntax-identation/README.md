# Python Sintaks dan Indentasi

Folder ini berisi contoh dasar sintaks Python, khususnya pentingnya indentasi sebagai penentu blok kode.

## File

| File | Fungsi |
|------|-------|
| `python-identation.py` | Contoh `if`/`else` dengan indentasi |
| `latihan-identation.py` | Latihan variabel, operator, dan `if`/`else` |

## Penjelasan per file

### `python-identation.py`

- Baris pertama adalah komentar: `# Python Identation > ini komentar`.
- `print("Hallo World")` → mencetak `Hallo World`.
- `if 5 > 3:` memiliki blok `print("5 lebih dari pada 3")` yang di-indentasi 4 spasi; bagian `else:` juga punya blok yang di-indentasi.
- Karena `5 > 3` bernilai `True`, output: `Hallo World` lalu `5 lebih dari pada 3`.

### `latihan-identation.py`

- `name = 'Ryan Ademaputra'` lalu `print(name)` → mencetak nama.
- `algoritmik = 2 + 3` → `5`.
- `if algoritmik == 4:` bernilai `False`, sehingga blok `else` dijalankan dan mencetak `Tidak Siap Belajar`.
- Output: `Ryan Ademaputra` lalu `Tidak Siap Belajar`.

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 python-identation.py
python3 latihan-identation.py
```

## Catatan

- Di Python, indentasi (umumnya 4 spasi) bukan gaya penulisan, tapi bagian dari sintaks: menentukan blok `if`, `else`, fungsi, dan loop.
- Tab dan spasi tidak dicampur dalam satu blok agar tidak muncul `IndentationError`.
