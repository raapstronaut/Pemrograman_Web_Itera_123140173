# Praktikum PAW Pertemuan 6 - Pyramid Framework
## Identitas Praktikan

- Nama: Muhamad Rafi Ilham
- NIM: 123140173
- Kelas: RB

## Deskripsi

Aplikasi RESTful API Manajemen Mahasiswa dan Matakuliah
menggunakan Pyramid Framework, PostgreSQL, SQLAlchemy ORM,
dan Alembic. Aplikasi ini menyediakan operasi CRUD
(Create, Read, Update, Delete) serta validasi data.

## Teknologi yang Digunakan

- Python 3.13.3
- Pyramid Framework
- PostgreSQL 17.12
- SQLAlchemy ORM
- Alembic
- Psycopg2
- Waitress
- cURL

## Instalasi dan Cara Menjalankan

### 1. Membuat Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Instalasi Dependensi

```powershell
python -m pip install --upgrade pip
pip install -e ".[testing]"
pip install psycopg2-binary
```

### 3. Konfigurasi Database PostgreSQL

Masuk ke PostgreSQL:

```powershell
psql -h localhost -p 5433 -U postgres -d postgres
```

Buat database dan user:

```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;

\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
\q
```

Konfigurasi koneksi database pada development.ini:

```ini
sqlalchemy.url = postgresql+psycopg2://pyramid_user:pyramid_pass@localhost:5433/pyramid_mahasiswa
```

Port 5433 digunakan karena port 5432 telah digunakan
oleh instance PostgreSQL lainnya.

### 4. Migrasi Database

```powershell
alembic -c development.ini upgrade head
```

### 5. Seeding Data Awal

```powershell
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

### 6. Menjalankan Server

```powershell
pserve development.ini --reload
```

Server dapat diakses melalui http://localhost:6543.

## REST API Endpoints

### Mahasiswa

| Method | Endpoint | Keterangan |
|--------|----------|------------|
| GET | /api/mahasiswa | Menampilkan seluruh mahasiswa |
| GET | /api/mahasiswa/{id} | Menampilkan detail mahasiswa |
| POST | /api/mahasiswa | Menambahkan mahasiswa |
| PUT | /api/mahasiswa/{id} | Memperbarui mahasiswa |
| DELETE | /api/mahasiswa/{id} | Menghapus mahasiswa |

### Matakuliah

| Method | Endpoint | Keterangan |
|--------|----------|------------|
| GET | /api/matakuliah | Menampilkan seluruh matakuliah |
| GET | /api/matakuliah/{id} | Menampilkan detail matakuliah |
| POST | /api/matakuliah | Menambahkan matakuliah |
| PUT | /api/matakuliah/{id} | Memperbarui matakuliah |
| DELETE | /api/matakuliah/{id} | Menghapus matakuliah |

## Hasil Pengujian

### A. REST API Mahasiswa (Hands-on)
#### 1. Read All
![Mahasiswa Read All](screenshots/mahasiswa_readall.png)

#### 2. Read One
![Mahasiswa Read One](screenshots/mahasiswa_readone.png)

#### 3. Create
![Mahasiswa Create](screenshots/mahasiswa_create.png)

#### 4. Validation (400 Bad Request)
![Mahasiswa Validation](screenshots/mahasiswa_val.png)

#### 5. Update
![Mahasiswa Update](screenshots/mahasiswa_update.png)

#### 6. Delete
![Mahasiswa Delete](screenshots/mahasiswa_delete.png)

#### 7. Not Found (404)
![Mahasiswa Not Found](screenshots/mahasiswa_notf.png)

### B. REST API Matakuliah (Tugas Praktikum)
#### 1. Read All
![Matakuliah Read All](screenshots/matakuliah_readall.png)

#### 2. Read One
![Matakuliah Read One](screenshots/matakuliah_readone.png)

#### 3. Create
![Matakuliah Create](screenshots/matakuliah_create.png)

#### 4. Validasi Field Wajib
![Matakuliah Validation](screenshots/matakuliah_val.png)

#### 5. Validasi SKS
![Matakuliah Validation SKS](screenshots/matakuliah_sksval.png)

#### 6. Validasi Semester
![Matakuliah Validation Semester](screenshots/matakuliah_smtval.png)

#### 7. Update
![Matakuliah Update](screenshots/matakuliah_update.png)

#### 8. Delete
![Matakuliah Delete](screenshots/matakuliah_delete.png)

#### 9. Not Found (404)
![Matakuliah Not Found](screenshots/matakuliah_notf.png)