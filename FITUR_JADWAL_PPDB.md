# Fitur Jadwal PPDB Otomatis

## Deskripsi

Sistem jadwal PPDB otomatis yang mengontrol kapan pendaftaran dibuka dan ditutup berdasarkan tanggal yang diset di database. Tidak perlu buka/tutup manual!

---

## 🎯 Fitur Utama

### Kontrol Otomatis
- ✅ Jadwal disimpan di database
- ✅ Backend mengecek waktu secara otomatis
- ✅ Frontend menampilkan status real-time
- ✅ Form disabled otomatis jika tutup

### 3 Status Pendaftaran

#### 🟡 Belum Buka
- Sebelum tanggal mulai
- Form disabled
- Tampilkan: "Pendaftaran akan dibuka pada [tanggal]"

#### 🟢 Sedang Buka
- Antara tanggal mulai dan selesai
- Form aktif
- Tampilkan: "Pendaftaran dibuka sampai [tanggal]"

#### 🔴 Sudah Tutup
- Setelah tanggal selesai
- Form disabled
- Tampilkan: "Pendaftaran telah ditutup"

---

## 📊 Database

### Tabel: `jadwal_ppdb`

```sql
CREATE TABLE jadwal_ppdb (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tahun_ajaran VARCHAR(9) NOT NULL UNIQUE,  -- Format: 2024/2025
    tanggal_mulai DATETIME NOT NULL,
    tanggal_selesai DATETIME NOT NULL,
    status ENUM('draft', 'active', 'closed') DEFAULT 'draft',
    keterangan TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
)
```

### Field Explanation

| Field | Type | Deskripsi |
|-------|------|-----------|
| `id` | INT | Primary key |
| `tahun_ajaran` | VARCHAR(9) | Tahun ajaran (2024/2025) - UNIQUE |
| `tanggal_mulai` | DATETIME | Kapan pendaftaran mulai |
| `tanggal_selesai` | DATETIME | Kapan pendaftaran selesai |
| `status` | ENUM | draft/active/closed |
| `keterangan` | TEXT | Keterangan tambahan |

### Status Field

- `draft` - Jadwal belum diaktifkan
- `active` - Jadwal aktif (dicek berdasarkan tanggal)
- `closed` - Jadwal ditutup manual

---

## 🚀 Setup

### 1. Buat Tabel

```bash
python scripts/create_jadwal_ppdb.py
```

Script ini akan:
- Membuat tabel `jadwal_ppdb`
- Insert data sample untuk tahun 2024/2025 dan 2025/2026

### 2. Restart Backend

```bash
# Stop backend (Ctrl+C)
# Start lagi
uvicorn main:app --reload --port 8000
```

### 3. Test

Buka http://localhost:5173/pendaftaran

---

## 💻 Cara Menggunakan

### Untuk Admin

#### Set Jadwal Baru

```sql
INSERT INTO jadwal_ppdb (tahun_ajaran, tanggal_mulai, tanggal_selesai, status, keterangan)
VALUES (
    '2025/2026',
    '2025-06-01 00:00:00',
    '2025-07-31 23:59:59',
    'active',
    'Pendaftaran Tahun Ajaran 2025/2026'
);
```

#### Update Jadwal

```sql
UPDATE jadwal_ppdb
SET tanggal_mulai = '2024-06-15 00:00:00',
    tanggal_selesai = '2024-08-15 23:59:59'
WHERE tahun_ajaran = '2024/2025';
```

#### Aktifkan Jadwal

```sql
UPDATE jadwal_ppdb
SET status = 'active'
WHERE tahun_ajaran = '2024/2025';
```

#### Tutup Jadwal Manual

```sql
UPDATE jadwal_ppdb
SET status = 'closed'
WHERE tahun_ajaran = '2024/2025';
```

### Untuk User

User tidak perlu melakukan apa-apa. Sistem otomatis menampilkan status:

1. **Belum Buka**: Tampil pesan kuning dengan tanggal pembukaan
2. **Sedang Buka**: Form aktif, bisa mendaftar
3. **Sudah Tutup**: Tampil pesan merah, form disabled

---

## 🔧 API Endpoints

### Check Jadwal PPDB

```
GET /api/v2/siswa/jadwal?tahun_ajaran=2024/2025
```

#### Response (Belum Buka)

```json
{
  "is_open": false,
  "status": "belum_buka",
  "message": "Pendaftaran akan dibuka pada 01 Juni 2024",
  "tanggal_buka": "2024-06-01T00:00:00",
  "tahun_ajaran": "2024/2025"
}
```

#### Response (Sedang Buka)

```json
{
  "is_open": true,
  "status": "buka",
  "message": "Pendaftaran dibuka sampai 31 Juli 2024",
  "tanggal_tutup": "2024-07-31T23:59:59",
  "tahun_ajaran": "2024/2025"
}
```

#### Response (Sudah Tutup)

```json
{
  "is_open": false,
  "status": "sudah_tutup",
  "message": "Pendaftaran telah ditutup",
  "tanggal_tutup": "2024-07-31T23:59:59",
  "tahun_ajaran": "2024/2025"
}
```

### Register (dengan Validasi Jadwal)

```
POST /api/v2/siswa/register
```

Jika pendaftaran tutup, akan return error 403:

```json
{
  "detail": {
    "message": "Pendaftaran telah ditutup",
    "status_info": {
      "is_open": false,
      "status": "sudah_tutup",
      "message": "Pendaftaran telah ditutup"
    }
  }
}
```

---

## 🎨 UI/UX

### Status Belum Buka (🟡)
- Background kuning (#fef3c7)
- Border kuning (#f59e0b)
- Icon: 🟡
- Pesan: "Pendaftaran akan dibuka pada [tanggal]"
- Tombol: "Kembali ke Beranda"

### Status Sedang Buka (🟢)
- Background hijau (#d1fae5)
- Border hijau (#10b981)
- Icon: 🟢
- Pesan: "Pendaftaran dibuka sampai [tanggal]"
- Form: Aktif dan bisa diisi

### Status Sudah Tutup (🔴)
- Background merah (#fee2e2)
- Border merah (#ef4444)
- Icon: 🔴
- Pesan: "Pendaftaran telah ditutup"
- Tombol: "Kembali ke Beranda"

---

## 📝 Testing

### Test Manual

#### 1. Test Belum Buka

```sql
UPDATE jadwal_ppdb
SET tanggal_mulai = DATE_ADD(NOW(), INTERVAL 1 DAY),
    tanggal_selesai = DATE_ADD(NOW(), INTERVAL 30 DAY),
    status = 'active'
WHERE tahun_ajaran = '2024/2025';
```

Buka http://localhost:5173/pendaftaran
Expected: Status kuning "Belum Buka"

#### 2. Test Sedang Buka

```sql
UPDATE jadwal_ppdb
SET tanggal_mulai = DATE_SUB(NOW(), INTERVAL 1 DAY),
    tanggal_selesai = DATE_ADD(NOW(), INTERVAL 30 DAY),
    status = 'active'
WHERE tahun_ajaran = '2024/2025';
```

Buka http://localhost:5173/pendaftaran
Expected: Status hijau "Sedang Buka", form aktif

#### 3. Test Sudah Tutup

```sql
UPDATE jadwal_ppdb
SET tanggal_mulai = DATE_SUB(NOW(), INTERVAL 30 DAY),
    tanggal_selesai = DATE_SUB(NOW(), INTERVAL 1 DAY),
    status = 'active'
WHERE tahun_ajaran = '2024/2025';
```

Buka http://localhost:5173/pendaftaran
Expected: Status merah "Sudah Tutup"

---

## 🔐 Keamanan

### Backend Validation
- Setiap request pendaftaran dicek jadwalnya
- Jika tutup, return error 403
- Tidak bisa bypass dari frontend

### Database Integrity
- `tahun_ajaran` UNIQUE - tidak bisa duplikat
- Status ENUM - hanya nilai yang valid
- Timestamp otomatis

---

## 📄 File yang Dibuat/Dimodifikasi

### Database
1. `scripts/create_jadwal_ppdb.py` - Script create table

### Backend
1. `app/db/models/jadwal_model.py` - Model JadwalPPDB
2. `app/modules/siswa/service_v2.py` - Functions:
   - `check_jadwal_ppdb()`
   - `get_jadwal_aktif()`
   - Update `create_pendaftaran()` dengan validasi jadwal
3. `app/modules/siswa/routes_v2.py` - Endpoint:
   - `GET /jadwal` - Check jadwal
   - Update `POST /register` dengan error handling

### Frontend
1. `frontend/src/pages/Pendaftaran.jsx` - Update dengan:
   - useEffect untuk check jadwal
   - Status display (belum buka/buka/tutup)
   - Conditional rendering form

### Documentation
1. `FITUR_JADWAL_PPDB.md` - Dokumentasi lengkap (file ini)

---

## 💡 Tips

### Untuk Development
```sql
-- Set jadwal buka sekarang untuk testing
UPDATE jadwal_ppdb
SET tanggal_mulai = NOW(),
    tanggal_selesai = DATE_ADD(NOW(), INTERVAL 7 DAY),
    status = 'active'
WHERE tahun_ajaran = '2024/2025';
```

### Untuk Production
```sql
-- Set jadwal real
UPDATE jadwal_ppdb
SET tanggal_mulai = '2024-06-01 00:00:00',
    tanggal_selesai = '2024-07-31 23:59:59',
    status = 'active'
WHERE tahun_ajaran = '2024/2025';
```

### Perpanjang Jadwal
```sql
-- Perpanjang 1 bulan
UPDATE jadwal_ppdb
SET tanggal_selesai = DATE_ADD(tanggal_selesai, INTERVAL 1 MONTH)
WHERE tahun_ajaran = '2024/2025';
```

---

## 🐛 Troubleshooting

### Form Tidak Muncul
**Penyebab:** Jadwal belum diset atau status bukan 'active'
**Solusi:**
```sql
SELECT * FROM jadwal_ppdb WHERE tahun_ajaran = '2024/2025';
-- Pastikan status = 'active' dan tanggal sudah benar
```

### Error "Pendaftaran Tutup" Padahal Masih Buka
**Penyebab:** Timezone server berbeda
**Solusi:** Cek waktu server dengan `SELECT NOW();`

### Jadwal Tidak Berubah
**Penyebab:** Cache atau backend belum restart
**Solusi:** Restart backend dan refresh browser

---

## 🎉 Kesimpulan

Sistem jadwal PPDB otomatis telah berhasil diimplementasikan dengan fitur:

✅ Kontrol otomatis berdasarkan database  
✅ 3 status (belum buka/buka/tutup)  
✅ UI yang user-friendly  
✅ Backend validation  
✅ Easy to manage via SQL  

**Status:** PRODUCTION READY ✓

---

**Dibuat:** 2024  
**Versi:** 1.0.0
