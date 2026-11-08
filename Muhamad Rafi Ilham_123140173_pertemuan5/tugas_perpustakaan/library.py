from library_item import LibraryItem

class Library:
    """Mengelola koleksi buku dan majalah di perpustakaan."""

    def __init__(self, nama):
        self.nama = nama
        self.__koleksi = []

    def tambah_item(self, item):
        """Menambahkan item ke koleksi jika ID belum terdaftar."""
        if not isinstance(item, LibraryItem):
            print("Gagal: Item harus berupa buku atau majalah.")
            return False

        for data in self.__koleksi:
            if data.id_item == item.id_item:
                print(f"Gagal: ID {item.id_item} sudah terdaftar.")
                return False

        self.__koleksi.append(item)
        print(f"Berhasil menambahkan: {item.judul}")
        return True

    def tampilkan_katalog(self):
        """Menampilkan seluruh item yang tersedia."""
        print("=" * 60)
        print(f"KATALOG {self.nama.upper()}".center(60))
        print("=" * 60)

        tersedia = False

        for item in self.__koleksi:
            if not item.is_dipinjam:
                print(item.get_detail())
                tersedia = True

        if not tersedia:
            print("Tidak ada item yang tersedia.")

        print("=" * 60)

    def cari_item(self, kata_kunci):
        """Mencari item berdasarkan ID atau judul."""
        kata_kunci = str(kata_kunci).lower()

        for item in self.__koleksi:
            if (
                kata_kunci == str(item.id_item).lower()
                or kata_kunci in item.judul.lower()
            ):
                return item

        return None