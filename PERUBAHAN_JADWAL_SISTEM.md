# PERUBAHAN SISTEM JADWAL PPDB

## 📋 Ringkasan Perubahan

Sistem jadwal PPDB telah diperbarui untuk menjadi lebih otomatis dan user-friendly.

---

## 🔄 Perubahan Database

### Tabel: `jadwal_ppdb` (db_admin)

#### ❌ Field yang Dihapus:
1. **`status`** (ENUM: draft/active/closed)
   - **Alasan**: Status sekarang otomatis berdasarkan tanggal
   - **Logika Baru**: 
     - Pendaftaran BUKA jika: `tanggal_mulai <= NOW() <= tanggal_selesai`
     - Pendaftaran TUTUP jika: `NOW() > tanggal_selesai`

2. **`tanggal_pengumuman`** (DATETIME)
   - **Alasan**: Tidak diperlukan, diganti dengan sistem hasil seleksi buka/tutup

#### ✏️ Field yang Direname:
1. **`tanggal_daftar_ulang_mulai`** → **`tanggal_hasil_buka`**
   - Tanggal mulai calon siswa bisa cek hasil seleksi

2. **`tanggal_daftar_ulang_selesai`** → **`tanggal_hasil_tutup`**
   - Tanggal batas akhir cek hasil seleksi

#### ✅ Field yang Tetap:
- `id` (INT, PRIMARY KEY)
- `tahun_ajaran` (VARCHAR(9), UNIQUE)
- `tanggal_mulai` (DATETIME) - Tanggal mulai pendaftaran
- `tanggal_selesai` (DATETIME) - Tanggal selesai pendaftaran
- `dokumen_daftar_ulang` (TEXT) - Dokumen yang perlu dibawa
- `keterangan` (TEXT)
- `created_at` (DATETIME)
- `updated_at` (DATETIME)

---

## 🎯 Logika Sistem Baru

### 1. **Pendaftaran (Otomatis)**

```python
def is_open():
    now = datetime.now()
    return tanggal_mulai <= now <= tanggal_selesai
```

**Status Pendaftaran:**
- ⏳ **Belum Buka**: `NOW() < tanggal_mulai`
- ✅ **Buka**: `tanggal_mulai <= NOW() <= tanggal_selesai`
- ❌ **Tutup**: `NOW() > tanggal_selesai`

**Tidak perlu manual set status!**

---

### 2. **Cek Hasil Seleksi (Otomatis)**

```python
def is_hasil_available():
    if not tanggal_hasil_buka:
        return False
    now = datetime.now()
    if tanggal_hasil_tutup:
        return tanggal_hasil_buka <= now <= tanggal_hasil_tutup
    return now >= tanggal_hasil_buka
```

**Status Hasil Seleksi:**
- ⏳ **Belum Buka**: `NOW() < tanggal_hasil_buka`
- ✅ **Buka**: `tanggal_hasil_buka <= NOW() <= tanggal_hasil_tutup`
- ❌ **Tutup**: `NOW() > tanggal_hasil_tutup`

---

## 🖥️ Perubahan Frontend

### **Halaman: Kelola Jadwal** (`KelolaJadwal.jsx`)

#### ❌ Dihapus:
1. Dropdown **Status** (Draft/Aktif/Ditutup)
2. Field **Tanggal Pengumuman Hasil**

#### ✏️ Diubah:
**Section "Jadwal Pengumuman & Daftar Ulang"** → **"Jadwal Hasil Seleksi"**

**Field baru:**
- **Hasil Seleksi Buka** (datetime-local)
  - Label: "Calon siswa bisa cek hasil mulai tanggal ini"
- **Hasil Seleksi Tutup** (datetime-local)
  - Label: "Batas akhir cek hasil seleksi"

---

### **Halaman: Cek Hasil** (`CekHasil.jsx`)

#### ✅ Ditambahkan:
**Error Alert** dengan styling merah jika:
- NIK tidak ditemukan
- Tanggal lahir salah
- Captcha salah

**Tampilan Error:**
```jsx
<div className="flex items-center gap-2.5 bg-red-50 border border-red-200 rounded-xl px-4 py-3 text-red-700 text-[13px]">
  <svg>...</svg>
  <span>{error}</span>
</div>
```

---

## 📊 Flow Sistem Baru

### **A. Proses Pendaftaran**

```
1. Admin set jadwal:
   - Tahun Ajaran: 2024/2025
   - Tanggal Mulai: 01/06/2024 08:00
   - Tanggal Selesai: 30/06/2024 17:00
   
2. Sistem otomatis:
   - Buka form pendaftaran pada 01/06/2024 08:00
   - Tutup form pendaftaran pada 30/06/2024 17:00
   
3. Calon siswa:
   - Bisa daftar antara 01/06 - 30/06
   - Setelah 30/06 → form otomatis disabled
```

---

### **B. Proses Cek Hasil**

```
1. Admin set jadwal hasil:
   - Hasil Seleksi Buka: 05/07/2024 10:00
   - Hasil Seleksi Tutup: 15/07/2024 17:00
   
2. Sistem otomatis:
   - Sebelum 05/07 10:00 → "Hasil belum diumumkan"
   - 05/07 10:00 - 15/07 17:00 → Bisa cek hasil
   - Setelah 15/07 17:00 → "Periode cek hasil telah ditutup"
   
3. Calon siswa:
   - Input NIK + Tanggal Lahir
   - Jawab captcha
   - Lihat hasil (diterima/ditolak/pending)
   - Jika diterima → lihat dokumen yang perlu dibawa
```

---

## 🔧 Cara Migrasi

### 1. **Update Database**

Jalankan script:
```bash
python update_jadwal_fields.py
```

Script akan:
- ❌ Drop kolom `status`
- ❌ Drop kolom `tanggal_pengumuman`
- ✏️ Rename `tanggal_daftar_ulang_mulai` → `tanggal_hasil_buka`
- ✏️ Rename `tanggal_daftar_ulang_selesai` → `tanggal_hasil_tutup`

---

### 2. **Update Backend**

File yang diupdate:
- ✅ `app/db/models/jadwal_model.py` - Model baru
- ✅ `app/modules/jadwal/routes.py` - API routes (jika perlu)

---

### 3. **Update Frontend**

File yang diupdate:
- ✅ `frontend/src/pages/KelolaJadwal.jsx` - Form kelola jadwal
- ✅ `frontend/src/pages/CekHasil.jsx` - Error alert (sudah ada)

---

## 📝 Contoh Penggunaan

### **Admin: Set Jadwal**

```
Tahun Ajaran: 2024/2025

Jadwal Pendaftaran:
├─ Tanggal Mulai: 01/06/2024 08:00
└─ Tanggal Selesai: 30/06/2024 17:00

Jadwal Hasil Seleksi:
├─ Hasil Seleksi Buka: 05/07/2024 10:00
└─ Hasil Seleksi Tutup: 15/07/2024 17:00

Dokumen yang Perlu Dibawa:
├─ Fotokopi Akta Kelahiran (2 lembar)
├─ Fotokopi Kartu Keluarga (2 lembar)
├─ Fotokopi KTP Orang Tua (2 lembar)
└─ Pas Foto 3x4 (4 lembar)
```

---

### **Calon Siswa: Cek Hasil**

**Scenario 1: Data Salah**
```
Input:
├─ NIK: 1234567890123456
└─ Tanggal Lahir: 01/01/2010

Output:
❌ Error (Red Alert):
"Data tidak ditemukan. Pastikan NIK dan tanggal lahir sudah benar."
```

**Scenario 2: Data Benar - Diterima**
```
Input:
├─ NIK: 3201012010010001
└─ Tanggal Lahir: 01/01/2010

Output:
✅ DITERIMA

Detail Pendaftaran:
├─ Nama: Ahmad Fauzi
├─ NIK: 3201012010010001
├─ Tanggal Lahir: 01 Januari 2010
├─ Alamat: Jl. Merdeka No. 123, Jakarta
└─ Jarak ke Sekolah: 2.5 km

Dokumen yang Perlu Dibawa:
☐ Fotokopi Akta Kelahiran (2 lembar)
☐ Fotokopi Kartu Keluarga (2 lembar)
☐ Fotokopi KTP Orang Tua (2 lembar)
☐ Pas Foto 3x4 (4 lembar)
```

---

## ✅ Keuntungan Sistem Baru

### 1. **Otomatis**
- ✅ Tidak perlu manual ubah status
- ✅ Sistem otomatis buka/tutup berdasarkan tanggal
- ✅ Mengurangi human error

### 2. **Lebih Jelas**
- ✅ Admin tahu kapan hasil bisa dicek
- ✅ Siswa tahu kapan bisa cek hasil
- ✅ Tidak ada kebingungan "kapan pengumuman?"

### 3. **User-Friendly**
- ✅ Error message jelas (red alert)
- ✅ Form lebih sederhana (tanpa dropdown status)
- ✅ Logika lebih intuitif

### 4. **Maintainable**
- ✅ Kode lebih bersih
- ✅ Logika lebih simple
- ✅ Mudah di-debug

---

## 🐛 Troubleshooting

### **Problem: Form pendaftaran tidak buka otomatis**

**Solusi:**
1. Cek tanggal server: `SELECT NOW();`
2. Pastikan `tanggal_mulai <= NOW() <= tanggal_selesai`
3. Cek timezone server

---

### **Problem: Hasil seleksi tidak bisa dicek**

**Solusi:**
1. Cek `tanggal_hasil_buka` sudah diset
2. Pastikan `NOW() >= tanggal_hasil_buka`
3. Cek apakah `NOW() <= tanggal_hasil_tutup` (jika diset)

---

### **Problem: Error "Data tidak ditemukan" terus**

**Solusi:**
1. Pastikan NIK 16 digit
2. Pastikan tanggal lahir format benar (YYYY-MM-DD)
3. Cek data di database: `SELECT * FROM siswa WHERE nik = '...'`

---

## 📚 Referensi

- **Database**: `db_admin.jadwal_ppdb`
- **Model**: `app/db/models/jadwal_model.py`
- **API**: `app/modules/jadwal/routes.py`
- **Frontend Jadwal**: `frontend/src/pages/KelolaJadwal.jsx`
- **Frontend Cek Hasil**: `frontend/src/pages/CekHasil.jsx`

---

**Dibuat**: 2024  
**Status**: ✅ Implemented  
**Versi**: 2.0 (Otomatis)
