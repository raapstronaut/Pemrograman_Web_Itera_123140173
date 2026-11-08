# Latihan Mandiri: Enkapsulasi Penggajian Karyawan

class Karyawan:
    UMR = 3200000

    def __init__(self, nama, jabatan, gaji_pokok):
        self.nama = nama
        self.jabatan = jabatan
        self.__gaji_pokok = 0
        self.gaji_pokok = gaji_pokok

    @property
    def gaji_pokok(self):
        """Mengembalikan nilai gaji pokok karyawan."""
        return self.__gaji_pokok

    @gaji_pokok.setter
    def gaji_pokok(self, gaji_baru):
        """Memvalidasi gaji agar tidak lebih rendah dari UMR."""
        if gaji_baru < self.UMR:
            raise ValueError("Gaji pokok tidak boleh di bawah UMR!")
        self.__gaji_pokok = gaji_baru

    def hitung_gaji_bersih(self, pajak_persen):
        """Menghitung gaji bersih setelah dipotong pajak."""
        return self.__gaji_pokok * (1 - pajak_persen / 100)


if __name__ == "__main__":
    karyawan = Karyawan("Rafi", "Software Developer", 5000000)

    print("=== INFORMASI KARYAWAN ===")
    print(f"Nama        : {karyawan.nama}")
    print(f"Jabatan     : {karyawan.jabatan}")
    print(f"Gaji Pokok  : Rp {karyawan.gaji_pokok:,.2f}")

    print("\n=== PERHITUNGAN GAJI ===")
    print(f"Pajak       : 5%")
    print(f"Gaji Bersih : Rp {karyawan.hitung_gaji_bersih(5):,.2f}")

    print("\n=== UJI VALIDASI GAJI ===")
    try:
        karyawan.gaji_pokok = 2500000
    except ValueError as err:
        print(f"Gagal: {err}")

    print(f"Gaji Saat Ini: Rp {karyawan.gaji_pokok:,.2f}")