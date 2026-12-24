# For and While Loops

Folder ini berisi contoh loop `for`, loop `while`, dan latihan yang memakai `break` / `continue`.

## File

| File | Fungsi |
|------|-------|
| `for.py` | Loop `for` pada `range` dan pada string |
| `while.py` | Loop `while` sederhana |
| `kontrol-loop.py` | Contoh `break` dan `continue` di dalam loop |
| `latihan-for-while-loops.py` | Latihan kombinasi `for` dan `while` |

## Penjelasan per file

### `for.py`

- `loop(n: int)` mencetak `0` sampai `n - 1` dengan `for i in range(n)`. Dengan `loop(10)` hasilnya `0`–`9`.
- `looping(x: str)` melakukan `for x in 'python': print(x)`, jadi mencetak huruf `p`, `y`, `t`, `h`, `o`, `n` satu per baris. Parameter `x` tidak dipakai; variabel loop menimpa nilainya.
- `main()` memanggil `loop(10)` lalu `looping('python')`.

### `while.py`

- `true(n: int)` menjalankan `while n < 100:` dan mencetak `Mari Berhitung`, lalu `n += 1`.
- Perhatikan barisnya `print(f"Mari Berhitung", {n})` **bukan** f-string utuh; `{n}` di sini adalah literal set, sehingga output seperti `Mari Berhitung {0}` sampai `Mari Berhitung {99}` (100 baris).
- `main()` memanggil `true(0)`.
- Di bawah blok `if __name__` ada baris `hitung = 0` yang dijalankan saat file di-import atau dijalankan sebagai skrip, tapi tidak memengaruhi output.

### `kontrol-loop.py`

- `kontrol(n: int)` memakai `for i in range(n)`:
  - `if i == n: break` — kondisi ini tidak pernah terpenuhi karena `range(n)` berhenti di `n - 1`
  - `if i % 2 == 0: continue` — melewatkan bilangan genap
  - jika keduanya tidak terjadi, mencetak `i`
- Dengan `kontrol(20)`, hasilnya bilangan ganjil `1` sampai `19`.

### `latihan-for-while-loops.py`

- `loop(n: int)` memakai `for i in range(n)` dan mencetak `i` bila `i % 2 == 1` (bilangan ganjil). Dengan `loop(20)`: `1`–`19`.
- `hitung(n: int)` memakai `while n < 100`, mencetak `angka ke- {n}`, lalu `n += 1`. Dengan `hitung(10)`: `angka ke- 10` sampai `angka ke- 99`.
- `main()` memanggil keduanya berurutan.

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 for.py
python3 while.py
python3 kontrol-loop.py
python3 latihan-for-while-loops.py
```

## Catatan

- `while.py` memakai `print(f"...", {n})` yang hanya f-string pada argumen pertama; ini menampilkan `{n}` secara literal.
- `kontrol-loop.py` memakai `break` untuk kondisi yang tidak akan pernah terjadi (`i == n`), jadi `break` tidak aktif.
- `latihan-for-while-loops.py` memakai `range(n)` tanpa argumen ketiga, jadi langkahnya default `1`.
