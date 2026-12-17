def cek_umur(umur):
    if umur < 0:
        raise ValueError('Umur tidak boleh negative')
    return umur