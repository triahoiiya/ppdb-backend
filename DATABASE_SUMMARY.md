# Database Structure Summary - PPDB System (NORMALIZED)

## Databases

### 1. db_admin
Database untuk autentikasi dan konten website

**Tables:**
- `admin_user` - Data admin untuk login
  - id, username, password (hashed), nama, created_at
  - Default admin: username='admin', password='admin123'
  
- `admin_session` - Session management
- `konten_hero` - Hero section content
- `konten_visi_misi` - Vision & mission content
- `konten_kepsek` - Principal info
- `konten_guru` - Teachers data
- `konten_galeri` - Gallery images

### 2. db_ppdb
Database untuk data pendaftaran siswa (NORMALIZED STRUCTURE)

**Tables:**

#### `siswa` - Main student personal data ONLY
- id (PK)
- nisn (UNIQUE, 10 digits)
- nik (UNIQUE, 16 digits)
- nama_lengkap
- jenis_kelamin (ENUM: L/P)
- agama
- tempat_lahir
- tanggal_lahir
- tinggi_badan (optional)
- berat_badan (optional)
- status (ENUM: pending/verified/rejected)
- catatan
- tanggal_daftar
- tanggal_verifikasi
- created_at
- updated_at

#### `alamat` - Separate address table
- id_alamat (PK)
- id_siswa (FK → siswa.id, ON DELETE CASCADE)
- alamat
- rt
- rw
- desa
- kecamatan
- kabupaten
- provinsi
- kode_pos
- created_at

#### `orang_tua` - Separate parents table
- id_orang_tua (PK)
- id_siswa (FK → siswa.id, ON DELETE CASCADE)
- jenis (ENUM: ayah/ibu)
- nama
- nik
- tahun_lahir
- pendidikan
- pekerjaan
- penghasilan
- created_at

#### `wali` - Separate guardian table (optional)
- id_wali (PK)
- id_siswa (FK → siswa.id, ON DELETE CASCADE)
- nama
- nik
- pendidikan
- pekerjaan
- penghasilan
- created_at

#### `prestasi` - Separate achievements table (optional)
- id_prestasi (PK)
- id_siswa (FK → siswa.id, ON DELETE CASCADE)
- nama_prestasi
- tingkat
- tahun
- created_at

## Data Flow

### Registration Process:
1. User fills form at `/pendaftaran`
2. Frontend sends nested JSON to `POST /api/siswa/register`
3. Backend saves to SEPARATE NORMALIZED TABLES:
   - `siswa` table: Personal data only (nisn, nik, nama, jenis_kelamin, agama, tempat_lahir, tanggal_lahir, tinggi_badan, berat_badan)
   - `alamat` table: Address data with foreign key to siswa
   - `orang_tua` table: 2 rows (ayah & ibu) with foreign key to siswa
   - `wali` table: 1 row (if exists) with foreign key to siswa
   - `prestasi` table: Multiple rows (if exists) with foreign key to siswa
4. All inserts in single transaction
5. Foreign keys: ON DELETE CASCADE (deleting siswa will delete all related data)

### Login Process:
1. Admin enters credentials at `/dashboard`
2. Frontend sends to `POST /api/auth/login`
3. Backend queries `db_admin.admin_user`
4. Password verified with bcrypt
5. JWT token returned

## Database Connections

- **db_ppdb**: Used by siswa endpoints (`/api/siswa/*`)
  - Connection: `get_db()` from `app/db/session.py`
  
- **db_admin**: Used by auth endpoints (`/api/auth/*`)
  - Connection: `get_db_admin()` from `app/db/session.py`

## Credentials

- **Admin Login:**
  - Username: `admin`
  - Password: `admin123`
  - Database: `db_admin.admin_user`

- **MySQL:**
  - Host: `localhost`
  - Port: `3307`
  - User: `root`
  - Password: `Admin123!`

## Features

✅ Form validation with red highlighting for errors
✅ Fully normalized database structure (no data duplication)
✅ Separate tables for alamat, orang_tua, wali, prestasi
✅ Foreign key constraints with CASCADE delete
✅ Admin authentication with hashed passwords
✅ JWT token-based session management
✅ Separate databases for admin and student data

## Benefits of Normalized Structure

1. **No Data Duplication** - Each piece of data stored once
2. **Easy to Query** - Can query specific data (e.g., all addresses, all parents)
3. **Flexible** - Easy to add more parents, guardians, or achievements
4. **Data Integrity** - Foreign keys ensure referential integrity
5. **Efficient Updates** - Update address without touching siswa table
