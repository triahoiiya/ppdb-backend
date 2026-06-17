# 🗄️ Struktur Database Final

## Overview
Sistem menggunakan 2 database terpisah untuk memisahkan data PPDB dan data admin/konten website.

## Database Structure

### 1. db_ppdb
Database khusus untuk data PPDB (Penerimaan Peserta Didik Baru)

**Tabel: 6**
- `pendaftaran` - Data pendaftaran siswa baru (4 rows)
- `siswa` - Data siswa legacy (4 rows)
- `keluarga` - Data keluarga siswa (8 rows)
- `alamat` - Data alamat (4 rows)
- `prestasi` - Data prestasi (1 row)
- `jadwal_ppdb` - Jadwal buka/tutup pendaftaran (2 rows)

**Koneksi:**
```python
# app/db/session.py
DATABASE_URL = "mysql+pymysql://root:Admin123!@localhost:3307/db_ppdb"
```

**Digunakan oleh:**
- Module `siswa` (pendaftaran, verifikasi, seleksi)
- Module `auth` (untuk cek data siswa)

---

### 2. db_admin
Database untuk data admin dan konten website

**Tabel: 8**
- `admin_user` - User admin (1 row)
- `admin_session` - Session admin (0 rows)
- `pengumuman` - Running text (3 rows)
- `konten_visi_misi` - Visi & Misi sekolah (1 row)
- `konten_kepsek` - Data Kepala Sekolah (1 row)
- `konten_guru` - Daftar guru (5 rows)
- `konten_galeri` - Galeri/Fasilitas (4 rows)
- `konten_hero` - Hero/Banner (0 rows)

**Koneksi:**
```python
# app/db/session_admin.py
DATABASE_URL_ADMIN = "mysql+pymysql://root:Admin123!@localhost:3307/db_admin"
```

**Digunakan oleh:**
- Module `auth` (login admin)
- Module `pengumuman` (running text)
- Module konten website (visi misi, guru, galeri - akan dibuat)

---

## Alasan Pemisahan Database

### 1. Separation of Concerns
- Data PPDB terpisah dari konten website
- Admin data dan konten website dalam satu database (karena admin yang kelola)
- Mudah untuk backup/restore per concern

### 2. Security
- Admin credentials dan konten website di database terpisah
- Data PPDB (sensitif) terpisah dari konten public

### 3. Maintainability
- Lebih mudah untuk development
- Bisa di-maintain oleh tim berbeda
- Migrasi lebih mudah

---

## Detail Tabel db_admin

### pengumuman (Running Text)
```sql
CREATE TABLE pengumuman (
    id INT AUTO_INCREMENT PRIMARY KEY,
    judul VARCHAR(200) NOT NULL,
    pesan TEXT NOT NULL,
    tipe ENUM('info', 'warning', 'success', 'danger') DEFAULT 'info',
    icon VARCHAR(10) DEFAULT '📢',
    is_active BOOLEAN DEFAULT TRUE,
    urutan INT DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
)
```

### konten_visi_misi
```sql
CREATE TABLE konten_visi_misi (
    id INT AUTO_INCREMENT PRIMARY KEY,
    visi TEXT,
    misi TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
)
```

### konten_kepsek
```sql
CREATE TABLE konten_kepsek (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100),
    nip VARCHAR(30),
    foto_url VARCHAR(500),
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
)
```

### konten_guru
```sql
CREATE TABLE konten_guru (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    nip VARCHAR(30),
    jabatan VARCHAR(100),
    foto_url VARCHAR(500),
    urutan INT,
    aktif TINYINT DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### konten_galeri (Fasilitas)
```sql
CREATE TABLE konten_galeri (
    id INT AUTO_INCREMENT PRIMARY KEY,
    judul VARCHAR(200),
    foto_url VARCHAR(500) NOT NULL,
    keterangan VARCHAR(300),
    urutan INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### konten_hero (Hero/Banner)
```sql
CREATE TABLE konten_hero (
    id INT AUTO_INCREMENT PRIMARY KEY,
    judul VARCHAR(200),
    subjudul VARCHAR(300),
    foto_url VARCHAR(500),
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
)
```

---

## Setup Instructions

### 1. Create Databases
```bash
# db_ppdb sudah ada
# db_admin sudah ada

# Migrate konten ke db_admin
python scripts/migrate_to_db_admin.py
```

### 2. Drop db_web (tidak digunakan lagi)
```bash
python scripts/drop_db_web.py
```

### 3. Verify Structure
```bash
python scripts/verify_all_databases.py
```

---

## Connection Configuration

### Environment Variables (.env)
```env
DB_HOST=localhost
DB_PORT=3307
DB_USER=root
DB_PASSWORD=Admin123!
```

### SQLAlchemy Sessions
```python
# db_ppdb
from app.db.session import get_db

# db_admin
from app.db.session_admin import get_db_admin
```

---

## Migration History

### v1 (Awal)
- Semua tabel di `db_ppdb`

### v2 (Pemisahan Admin)
- Tabel admin dipindah ke `db_admin`

### v3 (Konten Website)
- Tabel konten website dibuat di `db_web`
- Tabel `pengumuman` dan `konten_sekolah` di `db_web`

### v4 (Final - Current)
- `db_web` dihapus
- Konten website dipindah ke `db_admin`
- Menggunakan tabel existing: `konten_visi_misi`, `konten_guru`, `konten_galeri`, dll
- Tabel `pengumuman` dipindah ke `db_admin`

---

## Status
✅ db_ppdb - Data PPDB (6 tabel, 23 rows total)
✅ db_admin - Data admin + Konten website (8 tabel, 15 rows total)
✅ db_web - DIHAPUS (tidak digunakan lagi)
✅ Separation of concerns implemented
✅ All migrations completed
✅ Sample data created

---

## Next Steps
- [ ] Buat API routes untuk konten website (visi misi, guru, galeri)
- [ ] Buat halaman frontend untuk tampilkan konten
- [ ] Buat halaman admin untuk kelola konten
- [ ] Add database monitoring
- [ ] Setup automated backup
