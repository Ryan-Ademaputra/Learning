"""Modul Bawaan (Built-in Modules) dan Import Modul Lokal."""

import datetime as tanggal
import math
from random import randint

from exception_handling import bagi_sepuluh


def penjumlahan(a: int, b: int) -> int:
    return a + b


def main() -> None:
    print("=== Modul Bawaan ===")
    print("Akar 16:", math.sqrt(16))
    print("Angka acak 1-6:", randint(1, 6))
    print("Tanggal hari ini:", tanggal.date.today())

    print("\n=== Fungsi & Import Modul Lokal ===")
    print("Penjumlahan 1 + 9:", penjumlahan(1, 9))
    print("Hasil bagi_sepuluh(2) dari exception_handling.py:", bagi_sepuluh(2))


if __name__ == "__main__":
    main()
