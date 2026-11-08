# Latihan Mandiri: Class Buku dengan Diskon & Dunder Length

class Buku:
    def __init__(self, judul, penulis, harga_asli, jumlah_halaman):
        """Menginisialisasi informasi buku."""
        self.judul = judul
        self.penulis = penulis
        self.harga_asli = harga_asli
        self.jumlah_halaman = jumlah_halaman

    def hitung_harga_diskon(self, persen):
        """Menghitung harga buku setelah diskon dalam persen."""
        if not 0 <= persen <= 100:
            raise ValueError("Persentase diskon harus antara 0 dan 100.")
        return self.harga_asli * (1 - persen / 100)

    def __str__(self):
        """Mengembalikan informasi buku dalam bentuk teks."""
        return (
            f"Judul   : {self.judul}\n"
            f"Penulis : {self.penulis}\n"
            f"Harga   : Rp {self.harga_asli:,.2f}\n"
            f"Halaman : {self.jumlah_halaman}"
        )

    def __len__(self):
        """Mengembalikan jumlah halaman buku."""
        return self.jumlah_halaman


if __name__ == "__main__":
    buku = Buku("Atomic Habits", "James Clear", 150000, 320)

    print("=== INFORMASI BUKU ===")
    print(buku)

    print("\n=== PERHITUNGAN DISKON ===")
    print(f"Harga setelah diskon 20%: Rp {buku.hitung_harga_diskon(20):,.2f}")
    print(f"Jumlah halaman         : {len(buku)} halaman")