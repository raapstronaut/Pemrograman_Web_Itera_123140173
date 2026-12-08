# Praktikum PAW Pertemuan 7
## Basis Data: SQLAlchemy, Alembic & Pyramid

### Identitas Praktikan

- **Nama:** Muhamad Rafi Ilham
- **NIM:** 123140173
- **Kelas:** RB
- **Mata Kuliah:** Pemrograman Aplikasi Web
- **Pertemuan:** 7

## 1. Deskripsi Proyek

ProductsAPI merupakan aplikasi backend RESTful API yang dibangun menggunakan Pyramid Framework, SQLAlchemy ORM, PostgreSQL, Alembic, dan Marshmallow.

Aplikasi ini mengelola data produk dan kategori menggunakan dua model yang saling berelasi, yaitu `Category` dan `Product`. Aplikasi menyediakan operasi CRUD, validasi data, service layer, migrasi basis data, soft delete produk, serta pengujian otomatis dengan pytest.

## 2. Teknologi yang Digunakan

- Python 3.13.3
- Pyramid Framework 2.1
- PostgreSQL 17
- SQLAlchemy 2.0
- Alembic
- Marshmallow 3
- Psycopg2
- WebTest
- Pytest

## 3. Arsitektur Aplikasi

Aplikasi menggunakan arsitektur berlapis:

- **Models:** Mendefinisikan tabel dan relasi menggunakan SQLAlchemy ORM.
- **Schemas:** Memvalidasi data masukan dan melakukan serialisasi menggunakan Marshmallow.
- **Services:** Menangani logika bisnis, operasi database, dan soft delete.
- **Views:** Menerima HTTP request dan menghasilkan HTTP response.
- **Alembic:** Mengelola migrasi struktur database.

### Relasi Database

Dua model utama adalah:

**Category**
- `id`
- `name`
- `description`
- `created_at`
- `updated_at`

**Product**
- `id`
- `name`
- `description`
- `price`
- `sku`
- `is_active`
- `category_id`
- `created_at`
- `updated_at`

Relasi yang digunakan adalah **One-to-Many (1:N)**.

Satu kategori dapat memiliki banyak produk, sedangkan satu produk dapat terhubung ke satu kategori melalui foreign key `products.category_id` yang mereferensikan `categories.id`.

Kolom `category_id` pada database mengizinkan nilai NULL untuk kompatibilitas dengan data lama, tetapi validasi Marshmallow mewajibkan kategori untuk produk baru.

Contoh relasi:

| Category | Product |
|---|---|
| Elektronik | Laptop Premium |
| Elektronik | Smartphone Pro |
| Peralatan Kantor | Printer Laser |

## 4. Instalasi dan Konfigurasi

### 4.1 Membuat Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 4.2 Menginstal Dependensi

```powershell
python -m pip install -e ".[testing]"
python -m pip install "sqlalchemy>=2.0.31,<2.1" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"
```

### 4.3 Konfigurasi PostgreSQL

Siapkan database PostgreSQL bernama `products_api_db` dan akun database yang memiliki izin untuk membuat serta mengubah tabel.

Buat file `.env` pada direktori utama proyek:

```dotenv
DB_USER=nama_user_database
DB_PASSWORD=password_database
DB_HOST=localhost
DB_PORT=5433
DB_NAME=products_api_db

APP_SECRET=ganti_dengan_secret_lokal
DEBUG=true
```

Sesuaikan nilai dengan konfigurasi PostgreSQL di komputer masing-masing.

File `.env` tidak diunggah ke GitHub karena berisi informasi kredensial.

### 4.4 Migrasi Database

Jalankan:

```powershell
alembic -c development.ini upgrade head
```

Proyek memiliki dua migrasi utama:

1. Pembuatan tabel `products`.
2. Pembuatan tabel `categories` dan relasi foreign key `products.category_id`.

### 4.5 Seeding Data

```powershell
python -m products_api.scripts.initialize_db
```

Script memasukkan kategori Elektronik dan Aksesoris serta produk contoh Laptop Premium dan Smartphone Pro.

Script juga menghubungkan data produk lama ke kategori Elektronik jika belum memiliki kategori.

## 5. Menjalankan Aplikasi

Jalankan server:

```powershell
pserve development.ini
```

Server API berjalan pada:

`http://localhost:6543`

Endpoint daftar produk:

`http://localhost:6543/api/v1/products`

Endpoint daftar kategori:

`http://localhost:6543/api/v1/categories`

## 6. REST API Endpoints

### Product API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/v1/products` | Menampilkan seluruh produk aktif |
| GET | `/api/v1/products/{id}` | Menampilkan detail produk |
| POST | `/api/v1/products` | Menambahkan produk |
| PUT | `/api/v1/products/{id}` | Memperbarui produk |
| DELETE | `/api/v1/products/{id}` | Melakukan soft delete |

### Category API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/v1/categories` | Menampilkan seluruh kategori |
| GET | `/api/v1/categories/{id}` | Menampilkan detail kategori |
| POST | `/api/v1/categories` | Menambahkan kategori |
| PUT | `/api/v1/categories/{id}` | Memperbarui kategori |
| DELETE | `/api/v1/categories/{id}` | Menghapus kategori kosong |

## 7. Validasi Data

Validasi diterapkan menggunakan Marshmallow.

Validasi Product mencakup:

- Nama produk memiliki panjang 2–100 karakter.
- Harga minimal 0.01.
- SKU memiliki panjang 5–50 karakter dan harus unik.
- `category_id` wajib diisi ketika membuat produk baru.
- `category_id` harus merujuk pada kategori yang tersedia.

Validasi Category mencakup:

- Nama kategori memiliki panjang 2–100 karakter.
- Nama kategori tidak boleh duplikat.
- Deskripsi kategori maksimal 500 karakter.
- Kategori yang memiliki produk tidak dapat dihapus.

## 8. Implementasi Soft Delete

Penghapusan produk menggunakan mekanisme soft delete.

Saat endpoint DELETE dipanggil, produk tidak dihapus secara permanen dari tabel `products`, melainkan nilai `is_active` diubah menjadi `False`.

Produk yang tidak aktif tidak muncul pada endpoint GET seluruh produk aktif.

## 9. Pengujian Aplikasi

Pengujian manual REST API dilakukan untuk memverifikasi operasi CRUD Category dan Product, validasi data, serta hubungan kedua model.

Pengujian otomatis menggunakan pytest dan WebTest.

### Menjalankan Pengujian

```powershell
pytest tests/test_api_endpoints.py tests/test_products.py -v
```

### Hasil Pengujian

Empat pengujian berhasil:

1. `test_get_categories` — PASSED
2. `test_get_products` — PASSED
3. `test_invalid_category_name` — PASSED
4. `test_product_model` — PASSED

Hasil akhir: **4 passed, 2 warnings**.

### Screenshot Pytest

![Hasil Pengujian Pytest](screenshots/pytest_final.png)

## 10. Kesimpulan

Pada Praktikum PAW Pertemuan 7, aplikasi RESTful API berbasis Pyramid berhasil dikembangkan dengan integrasi PostgreSQL, SQLAlchemy ORM, Alembic, dan Marshmallow.

Implementasi dua model berelasi melalui foreign key dan relationship memungkinkan pengelolaan kategori serta produk secara terstruktur. Pemisahan models, schemas, services, dan views juga membuat logika aplikasi lebih modular.

Pengujian CRUD, validasi, relasi model, soft delete, dan unit test menunjukkan bahwa fitur utama aplikasi telah berjalan sesuai dengan pengujian yang dilakukan.