from library_item import Book, Magazine
from library import Library
from member import Member

def main():
    """Menjalankan pengujian sistem manajemen perpustakaan."""

    perpustakaan = Library("Perpustakaan ITERA")
    anggota = Member("AG001", "Rapi")

    buku1 = Book("BK001", "Pemrograman Python", "Budi Santoso")
    buku2 = Book("BK002", "Dasar Pemrograman OOP", "Siti Rahma")
    majalah1 = Magazine("MG001", "Teknologi Digital", "November 2026")

    print("=" * 60)
    print("SISTEM MANAJEMEN PERPUSTAKAAN".center(60))
    print("=" * 60)

    # 1. Menambahkan item ke perpustakaan
    print("\n=== MENAMBAHKAN ITEM ===")
    perpustakaan.tambah_item(buku1)
    perpustakaan.tambah_item(buku2)
    perpustakaan.tambah_item(majalah1)

    # 2. Menampilkan katalog perpustakaan
    print("\n=== KATALOG AWAL ===")
    perpustakaan.tampilkan_katalog()

    # 3. Mencari item berdasarkan ID dan judul
    print("\n=== PENCARIAN ITEM ===")
    for kata_kunci in ["BK002", "Teknologi", "Tidak Ada"]:
        hasil = perpustakaan.cari_item(kata_kunci)

        if hasil:
            print(f"Pencarian '{kata_kunci}': {hasil.get_detail()}")
        else:
            print(f"Pencarian '{kata_kunci}': Item tidak ditemukan.")

    # 4. Meminjam buku
    print("\n=== PEMINJAMAN ITEM ===")
    anggota.pinjam_item(buku1)
    print(f"Status peminjaman: {buku1.is_dipinjam}")
    anggota.tampilkan_pinjaman()

    # 5. Menampilkan katalog setelah peminjaman
    print("\n=== KATALOG SETELAH PEMINJAMAN ===")
    perpustakaan.tampilkan_katalog()

    # 6. Mengembalikan buku
    print("\n=== PENGEMBALIAN ITEM ===")
    anggota.kembalikan_item(buku1)
    print(f"Status peminjaman: {buku1.is_dipinjam}")

    # 7. Menampilkan katalog setelah pengembalian
    print("\n=== KATALOG SETELAH PENGEMBALIAN ===")
    perpustakaan.tampilkan_katalog()


if __name__ == "__main__":
    main()