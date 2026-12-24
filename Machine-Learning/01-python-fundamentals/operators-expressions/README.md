# Operator dan Ekspresi

Folder ini berisi contoh operator aritmatika, perbandingan, logika, penugasan, serta keanggotaan (`in` / `not in`).

## File

| File | Fungsi |
|------|-------|
| `operator.py` | Kumpulan contoh operator dan cetak hasilnya per grup |
| `latihan-operator.py` | Latihan kombinasi `%` dan `>` dalam kondisi `if` |

## Penjelasan per file

### `operator.py`

**Aritmatika** (`a` sampai `g`):
- `1 + 2` → `3`
- `1 - 2` → `-1`
- `1 * 2` → `2`
- `2 / 1` → `2.0` (float)
- `2 // 1` → `2`
- `1 % 2` → `1`
- `5 ** 2` → `25`

**Perbandingan** (`h` sampai `m`), semuanya `bool`:
- `1 == 2` → `False`
- `1 != 2` → `True`
- `1 > 2` → `False`
- `1 < 2` → `True`
- `1 >= 2` → `False`
- `1 <= 2` → `True`

**Logika**: tiga pola `if/else` semuanya menghasilkan `NGGA NGGA` karena kondisinya berisi perbandingan yang `False` (termasuk `1 > 2 or 2 < 1`, yang juga `False`).

**Penugasan** (`n` sampai `r`): `n = 1`, `o += 1` → `1`, `p -= 1` → `-1`, `q *= 1` → `0`, `r /= 2` → `0.0`.

**Keanggotaan**: `s = (1, 2, 3)` lalu `4 in s`; `t = (1, 2, 3)` lalu `2 not in t`. Keduanya adalah ekspresi yang dievaluasi tapi tidak dicetak, jadi tidak memunculkan output.

Program mencetak judul grup (`Aritmatika`, `Perbandingan`, `Penugasan`, `Keanggotaan`) dan nilainya. Contoh ringkas:

```
3
-1
2
2.0
2
1
25
False
True
False
True
False
True
1
1
-1
0
0.0
(1, 2, 3)
(1, 2, 3)
(1, 2, 3)
```

### `latihan-operator.py`

- `a = 17`, `b = 10`.
- Kondisi `a % 2 == 1 and (a > b)` → `True`, sehingga mencetak `17 adalah ganjil dan lebih besar dari 10`.
- Jika salah satu syarat salah, akan mencetak `17 tidak memenuhi salah satu syarat`.

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 operator.py
python3 latihan-operator.py
```

## Catatan

- `operator.py` memakai variabel kecil (`a`..`u`) agar contoh operator ringkas; ini bukan kode produksi.
- Ekspresi keanggotaan (`4 in s`, `2 not in t`) tidak ditampilkan karena hasilnya tidak di-`print`.
- `2 / 1` menghasilkan `2.0`, bukan `2`, karena `/` selalu `float`.
