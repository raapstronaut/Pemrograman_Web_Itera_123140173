class Member:
    """Mengelola data anggota dan peminjaman item perpustakaan."""

    def __init__(self, id_anggota, nama):
        self.id_anggota = id_anggota
        self.nama = nama
        self.__daftar_pinjaman = []

    def pinjam_item(self, item):
        """Meminjam item yang masih tersedia."""
        if item.pinjam():
            self.__daftar_pinjaman.append(item)
            print(f"{self.nama} berhasil meminjam: {item.judul}")
            return True

        print(f"Gagal: {item.judul} sedang dipinjam.")
        return False

    def kembalikan_item(self, item):
        """Mengembalikan item yang dipinjam oleh anggota."""
        if item not in self.__daftar_pinjaman:
            print(f"Gagal: {item.judul} bukan pinjaman {self.nama}.")
            return False

        if item.kembalikan():
            self.__daftar_pinjaman.remove(item)
            print(f"{self.nama} berhasil mengembalikan: {item.judul}")
            return True

        return False

    def tampilkan_pinjaman(self):
        """Menampilkan daftar item yang sedang dipinjam anggota."""
        print(f"\nDaftar pinjaman {self.nama}:")

        if not self.__daftar_pinjaman:
            print("Tidak ada item yang dipinjam.")
            return

        for item in self.__daftar_pinjaman:
            print(f"- {item.get_detail()}")