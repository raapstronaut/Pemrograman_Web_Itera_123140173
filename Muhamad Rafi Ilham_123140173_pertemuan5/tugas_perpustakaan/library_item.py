from abc import ABC, abstractmethod

class LibraryItem(ABC):
    """Abstract class untuk item perpustakaan."""

    def __init__(self, id_item, judul):
        self._id_item = id_item
        self._judul = judul
        self.__is_dipinjam = False

    @property
    def id_item(self):
        """Mengembalikan ID item."""
        return self._id_item

    @property
    def judul(self):
        """Mengembalikan judul item."""
        return self._judul

    @property
    def is_dipinjam(self):
        """Mengembalikan status peminjaman item."""
        return self.__is_dipinjam

    def pinjam(self):
        """Mengubah status item menjadi dipinjam."""
        if self.__is_dipinjam:
            return False

        self.__is_dipinjam = True
        return True

    def kembalikan(self):
        """Mengubah status item menjadi tersedia."""
        if not self.__is_dipinjam:
            return False

        self.__is_dipinjam = False
        return True

    @abstractmethod
    def get_detail(self):
        """Mengembalikan detail item perpustakaan."""
        pass


class Book(LibraryItem):
    """Class buku yang mewarisi LibraryItem."""

    def __init__(self, id_item, judul, penulis):
        super().__init__(id_item, judul)
        self.penulis = penulis

    def get_detail(self):
        """Mengembalikan informasi buku."""
        return (
            f"[Buku] {self.id_item} | "
            f"{self.judul} | Penulis: {self.penulis}"
        )


class Magazine(LibraryItem):
    """Class majalah yang mewarisi LibraryItem."""

    def __init__(self, id_item, judul, edisi):
        super().__init__(id_item, judul)
        self.edisi = edisi

    def get_detail(self):
        """Mengembalikan informasi majalah."""
        return (
            f"[Majalah] {self.id_item} | "
            f"{self.judul} | Edisi: {self.edisi}"
        )