# 🗄️ Struktur Database Final

## Overview
Sistem menggunakan 3 database terpisah untuk memisahkan concern dan meningkatkan maintainability.

## Database Structure

### 1. db_ppdb (Port 3307)
Database khusus untuk data PPDB (Penerimaan Peserta Didik Baru)

**Tabel:**
- `pendaftaran` - Data pendaftaran siswa baru
- `siswa` - Data siswa (legacy, untuk backward compatibility)
- `keluarga` - Data keluarga siswa
- `jadwal_ppdb` - Jadwal buka/tutup pendaftaran

**Koneksi:**
```python
# app/db/session.py
DATABASE_URL = "mysql+pymysql://root:Admin123!@localhost:3307/db_ppdb"
```

**Digunakan oleh:**
- Module `siswa` (pendaftaran, verifikasi, seleksi)
- Module `auth` (untuk cek data siswa)

---

### 2. db_admin (Port 3307)
Database khusus untuk data admin dan autentikasi

**Tabel:**
- `admin_user` - Data user admin (username, password hash, role)

**Koneksi:**
```python
# Menggunakan koneksi langsung di auth module
# Tidak menggunakan SQLAlchemy ORM
```

**Digunakan oleh:**
- Module `auth` (login, register admin)

---

### 3. db_web (Port 3307)
Database khusus untuk konten website (CMS)

**Tabel:**
- `pengumuman` - Running text / pengumuman
- `konten_sekolah` - Konten profil, visi misi, struktur guru, fasilitas

**Koneksi:**
```python
# app/db/session_web.py
DATABASE_URL_WEB = "mysql+pymysql://root:Admin123!@localhost:3307/db_web"
```

**Digunakan oleh:**
- Module `pengumuman` (running text)
- Module `konten` (konten sekolah)

---

## Alasan Pemisahan Database

### 1. Separation of Concerns
- PPDB data terpisah dari konten website
- Admin data terpisah untuk keamanan
- Mudah untuk backup/restore per concern

### 2. Scalability
- Bisa dipindah ke server berbeda jika perlu
- Bisa di-scale secara independen
- Bisa menggunakan database engine berbeda

### 3. Security
- Admin credentials di database terpisah
- Bisa set permission berbeda per database
- Lebih mudah untuk audit

### 4. Maintainability
- Lebih mudah untuk development
- Bisa di-maintain oleh tim berbeda
- Migrasi lebih mudah

---

## Detail Tabel

### db_ppdb.pendaftaran
```sql
CREATE TABLE pendaftaran (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama_lengkap VARCHAR(200) NOT NULL,
    jenis_kelamin ENUM('L', 'P') NOT NULL,
    tempat_lahir VARCHAR(100) NOT NULL,
    tanggal_lahir DATE NOT NULL,
    nik VARCHAR(16) UNIQUE NOT NULL,
    alamat TEXT NOT NULL,
    rt VARCHAR(5),
    rw VARCHAR(5),
    kelurahan VARCHAR(100),
    kecamatan VARCHAR(100),
    kota VARCHAR(100),
    provinsi VARCHAR(100),
    kode_pos VARCHAR(10),
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    jarak_ke_sekolah DECIMAL(5, 2),
    nama_ayah VARCHAR(200),
    nama_ibu VARCHAR(200),
    no_hp_ortu VARCHAR(20),
    status_verifikasi ENUM('pending', 'verified', 'rejected') DEFAULT 'pending',
    status_seleksi ENUM('menunggu', 'diterima', 'ditolak') DEFAULT 'menunggu',
    catatan_admin TEXT,
    tahun_ajaran VARCHAR(20),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
)
```

### db_ppdb.jadwal_ppdb
```sql
CREATE TABLE jadwal_ppdb (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tahun_ajaran VARCHAR(20) NOT NULL,
    tanggal_mulai DATETIME NOT NULL,
    tanggal_selesai DATETIME NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

### db_admin.admin_user
```sql
CREATE TABLE admin_user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100),
    role VARCHAR(20) DEFAULT 'admin',
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

### db_web.pengumuman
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

### db_web.konten_sekolah
```sql
CREATE TABLE konten_sekolah (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kategori ENUM('profil', 'visi_misi', 'struktur_guru', 'fasilitas') NOT NULL,
    judul VARCHAR(200) NOT NULL,
    konten TEXT NOT NULL,
    gambar_url VARCHAR(500) NULL,
    urutan INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
)
```

---

## Setup Instructions

### 1. Create All Databases
```bash
# Create db_ppdb (sudah ada)
# Create db_admin
python scripts/create_admin.py

# Create db_web
python scripts/create_db_web.py
```

### 2. Cleanup Old Tables (Optional)
```bash
# Hapus tabel web dari db_ppdb
python scripts/cleanup_web_tables_from_ppdb.py
```

### 3. Verify Structure
```bash
# Check db_ppdb
mysql -u root -p -P 3307 -e "USE db_ppdb; SHOW TABLES;"

# Check db_admin
mysql -u root -p -P 3307 -e "USE db_admin; SHOW TABLES;"

# Check db_web
mysql -u root -p -P 3307 -e "USE db_web; SHOW TABLES;"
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

# db_web
from app.db.session_web import get_db_web

# db_admin (direct connection)
import mysql.connector
conn = mysql.connector.connect(
    host='localhost',
    port=3307,
    user='root',
    password='Admin123!',
    database='db_admin'
)
```

---

## Migration Notes

### From Old Structure
Jika sebelumnya menggunakan struktur lama:
1. Tabel `pengumuman` dan `konten_sekolah` dipindah dari `db_ppdb` ke `db_web`
2. Model diupdate untuk menggunakan `BaseWeb` dan `get_db_web`
3. Routes diupdate untuk menggunakan session db_web

### Data Migration
Data sample sudah otomatis dibuat oleh script:
- `scripts/create_db_web.py` → 4 pengumuman + 11 konten sekolah

---

## Backup & Restore

### Backup Individual Database
```bash
# Backup db_ppdb
mysqldump -u root -p -P 3307 db_ppdb > backup_ppdb.sql

# Backup db_admin
mysqldump -u root -p -P 3307 db_admin > backup_admin.sql

# Backup db_web
mysqldump -u root -p -P 3307 db_web > backup_web.sql
```

### Restore
```bash
mysql -u root -p -P 3307 db_ppdb < backup_ppdb.sql
mysql -u root -p -P 3307 db_admin < backup_admin.sql
mysql -u root -p -P 3307 db_web < backup_web.sql
```

---

## Status
✅ db_ppdb - Data PPDB (pendaftaran, siswa, jadwal)
✅ db_admin - Data admin (user admin)
✅ db_web - Konten website (pengumuman, konten_sekolah)
✅ Separation of concerns implemented
✅ All migrations completed
✅ Sample data created

## Next Steps
- [ ] Add database monitoring
- [ ] Setup automated backup
- [ ] Add database replication (if needed)
- [ ] Performance optimization per database
