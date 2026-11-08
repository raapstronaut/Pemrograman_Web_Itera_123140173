# Praktikum Pemrograman Web - Pertemuan 5

## Identitas Mahasiswa
- **Nama:** Muhamad Rafi Ilham
- **NIM:** 123140173
- **Kelas:** RB

## 1. Deskripsi
Praktikum ini membahas penerapan Object-Oriented Programming (OOP) menggunakan Python, meliputi class, object, inheritance, encapsulation, polymorphism, dan abstraction.

Tugas utama berupa Sistem Manajemen Perpustakaan Sederhana yang memiliki fitur:
- Menambahkan buku dan majalah ke perpustakaan.
- Menampilkan katalog item yang tersedia.
- Mencari item berdasarkan judul atau ID.
- Melakukan peminjaman dan pengembalian item.
- Menampilkan status ketersediaan item.

## 2. Implementasi OOP
- **Class & Object:** Class `Library`, `LibraryItem`, `Book`, `Magazine`, dan `Member`.
- **Inheritance:** Class `Book` dan `Magazine` mewarisi `LibraryItem`.
- **Encapsulation:** Penggunaan atribut private `__koleksi` dan `__is_dipinjam`, serta property decorator.
- **Polymorphism:** Method `get_detail()` memiliki implementasi berbeda pada buku dan majalah.
- **Abstraction:** Abstract class `LibraryItem` menggunakan `ABC` dan `@abstractmethod`.

## 3. Teknologi
- Python 3.13.3
- Visual Studio Code
- Git dan GitHub

## 4. Cara Menjalankan
Buka folder `tugas_perpustakaan` melalui terminal VS Code, kemudian jalankan:

```bash
python main.py
```

Program akan menampilkan hasil penambahan item, katalog, pencarian, peminjaman, dan pengembalian.

## 5. Screenshot Hasil Pengujian

### Penambahan Item dan Katalog
![Penambahan dan Katalog](screenshots/hasil_tambah_katalog.png)

### Pencarian Item
![Pencarian Item](screenshots/hasil_pencarian.png)

### Peminjaman Item
![Peminjaman Item](screenshots/hasil_peminjaman.png)

### Pengembalian Item
![Pengembalian Item](screenshots/hasil_pengembalian.png)

## 6. Kesimpulan
Praktikum ini berhasil menerapkan konsep OOP Python melalui sistem perpustakaan sederhana. Penggunaan class, inheritance, encapsulation, polymorphism, dan abstraction membuat kode lebih terstruktur dan mudah dikembangkan.