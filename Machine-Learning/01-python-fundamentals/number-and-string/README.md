# Number dan String

Folder ini berisi contoh operasi aritmatika pada angka dan metode manipulasi string.

## File

| File | Fungsi |
|------|-------|
| `number.py` | Operasi aritmatka: `+`, `/`, `//`, `%`, `**` |
| `string.py` | Metode string: `len`, `upper`, `lower`, slicing, `replace`, f-string |
| `latihan-string-number.py` | Latihan `strip`, `upper`, dan `len` pada string |

## Penjelasan per file

### `number.py`

- `a = 10`, `b = 3`.
- `a + b` → `13`
- `a / b` → `3.3333333333333335` (hasil pembagian selalu `float`)
- `a // b` → `3` (pembagian bulat)
- `a % b` → `1` (sisa bagi)
- `a ** b` → `1000` (pangkat)
- Setiap hasil dicetak langsung di baris kode, tanpa fungsi `main`.

### `string.py`

- `kata = 'Machine Learning'`
- `len(kata)` → `16`
- `kata.upper()` → `MACHINE LEARNING`
- `kata.lower()` → `machine learning`
- `kata[0]` → `M`
- `kata[0:7]` → `Machine` (slice dari indeks 0 sampai 6)
- `kata.replace('Machine', 'Deep')` → `Deep Learning`
- Lalu `nama = 'Ryan'` dan f-string `Hallo, {nama}!` → `Hallo, Ryan!`

### `latihan-string-number.py`

- `nama = ' Belajar python '` (ada spasi di awal dan akhir)
- `nama.strip()` → `Belajar python` (spasi tepi dihapus)
- `nama.upper()` → ` BELAJAR PYTHON ` (spasi tepi tetap ada)
- `len(nama)` → `16` (dihitung sebelum `strip`, jadi spasi ikut dihitung)

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 number.py
python3 string.py
python3 latihan-string-number.py
```

## Catatan

- Ketiganya langsung berjalan saat dijalankan; tidak ada `if __name__ == "__main__"`.
- `/` selalu menghasilkan `float`, sedangkan `//` menghasilkan hasil bulat (dan bisa `float` kalau salah satu operand `float`).
