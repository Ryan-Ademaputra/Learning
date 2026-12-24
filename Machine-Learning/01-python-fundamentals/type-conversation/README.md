# Type Conversation (Konversi Tipe)

Folder ini berisi contoh konversi tipe data dengan `int()`, `float()`, `str()`, dan `bool()`, plus latihan yang menunjukkannya.

## File

| File | Fungsi |
|------|-------|
| `type-conver.py` | Contoh konversi tipe dan penambahan umur |
| `latihan-type-conver.py` | Latihan penjumlahan dua input (hasil concatenation) |

## Penjelasan per file

### `type-conver.py`

- `int('25')` → `25` (string ke integer)
- `float('3.5')` → `3.5` (string ke float)
- `str(100)` → `'100'` (integer ke string)
- `bool(0)` → `False` (angka 0 dianggap False)
- Keempat hasilnya tidak dicetak, hanya dievaluasi.
- `umur = input('Umur: ')` menghasilkan `string`; lalu `umur = int(umur)` mengonversinya; `print(umur + 1)` menambahkan 1.
- Contoh input `20` → output `21`.

### `latihan-type-conver.py`

- `x = input('Masukan bilangan: ')` dan `y = input(...)` keduanya berupa `string`.
- `penjumlahan = x + y` menghubungkan dua string (concatenation), bukan penjumlahan angka.
- Contoh input `3` lalu `4` → output `34`, bukan `7`.
- Untuk benar-benar menjumlahkan, perlu `int(x) + int(y)`.

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 type-conver.py
python3 latihan-type-conver.py
```

## Catatan

- `input()` selalu mengembalikan `string`, jadi konversi eksplisit diperlukan untuk aritmatika.
- `bool(0)` dan `bool('')` bernilai `False`; `bool('0')` bernilai `True` karena string tidak kosong.
