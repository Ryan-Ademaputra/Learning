# Kondisional (`if`)

Folder ini berisi latihan percabangan dengan `if` berurutan (bukan `elif`), dua file contoh dan dua file latihan.

## File

| File | Fungsi |
|------|-------|
| `conditional.py` | Fungsi `tentukan_grade(nilai)` + program utama untuk menentukan grade dari angka nilai |
| `latihan-conditional-statements.py` | Versi latihan: kategori umur (Anak - anak / Remaja / Dewasa) |

## Penjelasan per file

### `conditional.py`

- `tentukan_grade(nilai: int) -> str` mengecek berurutan:
  - `nilai >= 85` → `"A"`
  - `nilai >= 75` → `"B"`
  - `nilai >= 65` → `"C"`
  - selain itu → `"D"`
- `main()` membaca input dengan prompt `Berapa Nilai Kamu: `, mengonversi ke `int`, lalu mencetak `Nilai kamu {grade}`.
- Contoh: input `90` → `Nilai kamu A`.
- Karena `if` bukan `elif`, semua kondisi tetap diperiksa secara berurutan, tetapi karena setiap kondisi `return` langsung, hasilnya sama seperti `elif`.
- Tidak ada validasi input: jika pengguna mengetik bukan angka, `int()` akan memunculkan `ValueError` dan program berhenti.

### `latihan-conditional-statements.py`

- `kategori_umur(umur: int) -> str`:
  - `umur < 13` → `"Anak - anak"`
  - `umur < 18` → `"Remaja"`
  - selain itu → `"Dewasa"`
- `main()` meminta `Berapa umur kamu? ` lalu mencetak `Kamu {kategori}`.
- Contoh: input `15` → `Kamu Remaja`.
- Sama seperti file di atas, tidak ada penanganan untuk input non-angka.

## Cara menjalankan

Dari dalam folder ini:

```bash
python3 conditional.py
python3 latihan-conditional-statements.py
```

## Catatan

- Keduanya memakai pola `if` berurutan dengan `return`, bukan `elif`.
- Keduanya langsung memanggil `input()` di `main()` dan tidak memeriksa tipe hasilnya.
