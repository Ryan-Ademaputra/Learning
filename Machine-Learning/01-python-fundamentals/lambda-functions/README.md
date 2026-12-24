# Lambda Functions

Folder ini berisi contoh fungsi anonim `lambda` dan latihan pemakaiannya untuk mengurutkan data.

## File

| File | Fungsi |
|------|-------|
| `lambda.py` | Lambda untuk kuadrat dan sebagai `key` pada `sort` |
| `latihan-lambda.py` | Latihan mengurutkan daftar string berdasarkan panjangnya |

## Penjelasan per file

### `lambda.py`

- `kuadrat = lambda x: x ** 2` lalu `print(kuadrat(4))` → mencetak `16`.
- `data = [(1, 'c'), (2, 'a'), (3, 'b')]` diurutkan dengan `data.sort(key=lambda item: item[1])`, yaitu berdasarkan elemen kedua (huruf). Hasil: `[(2, 'a'), (3, 'b'), (1, 'c')]`.
- Lambda di sini berperan sebagai fungsi yang dipakai sebagai `key`; hasilnya adalah fungsi anonim tanpa nama.

### `latihan-lambda.py`

- `data = ['pisang', 'strawberi', 'mangga']` diurutkan dengan `key=lambda item: len(item)`, yaitu berdasarkan panjang string.
- Hasil: `['pisang', 'mangga', 'strawberi']`. `pisang` dan `mangga` sama panjang (6), jadi urutannya tetap seperti asal karena `sort` stabil.

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 lambda.py
python3 latihan-lambda.py
```

## Catatan

- `lambda` hanya bisa berisi satu ekspresi; tidak ada pernyataan seperti `if` atau `assign`.
- `data.sort(...)` mengubah list di tempat (return `None`), sedangkan `sorted(...)` akan menghasilkan list baru.
