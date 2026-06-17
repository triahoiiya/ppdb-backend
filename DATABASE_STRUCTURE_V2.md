# Struktur Database PPDB v2.0

## 📋 Ringkasan Perubahan

Struktur database telah diperbaiki untuk memisahkan **data master siswa** dari **proses pendaftaran**, sehingga mendukung:
- ✅ Multi tahun ajaran
- ✅ Tracking pendaftaran per tahun
- ✅ Data siswa yang lebih bersih
- ✅ Relasi keluarga yang lebih fleksibel

---

## 🗂️ Struktur Tabel Baru

### 1. Tabel `siswa` (Data Master)
**Fungsi**: Menyimpan data tetap siswa (biodata)

```sql
CREATE TABLE siswa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nisn VARCHAR(10) UNIQUE NOT NULL,
    nik VARCHAR(16) UNIQUE NOT NULL,  -- ✨ Sekarang UNIQUE
    nama_lengkap VARCHAR(100) NOT NULL,
    jenis_kelamin ENUM('L', 'P') NOT NULL,
    agama VARCHAR(20),
    tempat_lahir VARCHAR(50),
    tanggal_lahir DATE,
    tinggi_badan INT,
    berat_badan INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
```

**Perubahan**:
- ❌ Dihapus: `status` (pindah ke `pendaftaran`)
- ❌ Dihapus: `tanggal_daftar` (pindah ke `pendaftaran`)
- ✅ Ditambah: `UNIQUE` constraint pada `nik`

---

### 2. Tabel `pendaftaran` (Proses PPDB) ⭐ BARU
**Fungsi**: Tracking proses pendaftaran per tahun ajaran

```sql
CREATE TABLE pendaftaran (
    id_pendaftaran INT AUTO_INCREMENT PRIMARY KEY,
    id_siswa INT NOT NULL,
    tahun_ajaran VARCHAR(9) NOT NULL,  -- Format: 2024/2025
    nomor_pendaftaran VARCHAR(20) UNIQUE NOT NULL,
    tanggal_daftar DATETIME DEFAULT CURRENT_TIMESTAMP,
    status ENUM('pending', 'verified', 'rejected') DEFAULT 'pending',
    catatan TEXT,
    verified_by INT,
    verified_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (id_siswa) REFERENCES siswa(id) ON DELETE CASCADE,
    UNIQUE KEY unique_siswa_tahun (id_siswa, tahun_ajaran)
);
```

**Keuntungan**:
- ✅ Siswa bisa daftar ulang di tahun berbeda
- ✅ History pendaftaran tersimpan
- ✅ Nomor pendaftaran unik per tahun
- ✅ Tracking verifikasi (siapa & kapan)

---

### 3. Tabel `keluarga` (Gabungan Orang Tua & Wali) ⭐ BARU
**Fungsi**: Data keluarga (ayah, ibu, wali) dalam satu tabel

```sql
CREATE TABLE keluarga (
    id_keluarga INT AUTO_INCREMENT PRIMARY KEY,
    id_siswa INT NOT NULL,
    hubungan ENUM('ayah', 'ibu', 'wali') NOT NULL,
    nama VARCHAR(100) NOT NULL,
    nik VARCHAR(16),
    tahun_lahir YEAR,
    pendidikan VARCHAR(50),
    pekerjaan VARCHAR(100),
    penghasilan DECIMAL(15,2),
    no_hp VARCHAR(15),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (id_siswa) REFERENCES siswa(id) ON DELETE CASCADE
);
```

**Keuntungan**:
- ✅ Struktur lebih sederhana (1 tabel vs 2 tabel)
- ✅ Mudah query semua anggota keluarga
- ✅ Fleksibel untuk tambah hubungan lain (kakek, nenek, dll)

**Menggantikan**:
- ❌ Tabel `orang_tua` (deprecated)
- ❌ Tabel `wali` (deprecated)

---

### 4. Tabel `alamat` (Ditingkatkan)
**Fungsi**: Data alamat siswa

```sql
CREATE TABLE alamat (
    id_alamat INT AUTO_INCREMENT PRIMARY KEY,
    id_siswa INT NOT NULL,
    jenis_alamat ENUM('domisili', 'kk') DEFAULT 'domisili',  -- ✨ BARU
    alamat TEXT,
    rt VARCHAR(3),
    rw VARCHAR(3),
    desa VARCHAR(50),
    kecamatan VARCHAR(50),
    kabupaten VARCHAR(50),
    provinsi VARCHAR(50),
    kode_pos VARCHAR(5),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (id_siswa) REFERENCES siswa(id) ON DELETE CASCADE
);
```

**Perubahan**:
- ✅ Ditambah: `jenis_alamat` (domisili / KK)

---

### 5. Tabel `prestasi` (Tidak Berubah)
**Fungsi**: Data prestasi siswa

```sql
CREATE TABLE prestasi (
    id_prestasi INT AUTO_INCREMENT PRIMARY KEY,
    id_siswa INT NOT NULL,
    nama_prestasi VARCHAR(100),
    tingkat VARCHAR(50),
    tahun YEAR,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (id_siswa) REFERENCES siswa(id) ON DELETE CASCADE
);
```

---

## 🔄 Relasi Antar Tabel

```
siswa (1) ──┬── (N) pendaftaran
            ├── (N) alamat
            ├── (N) keluarga
            └── (N) prestasi
```

---

## 📊 Contoh Query

### 1. Ambil Data Pendaftar Tahun 2024/2025
```sql
SELECT 
    s.nama_lengkap,
    s.nisn,
    p.nomor_pendaftaran,
    p.tanggal_daftar,
    p.status
FROM siswa s
JOIN pendaftaran p ON s.id = p.id_siswa
WHERE p.tahun_ajaran = '2024/2025'
ORDER BY p.tanggal_daftar DESC;
```

### 2. Ambil Data Lengkap Siswa dengan Keluarga
```sql
SELECT 
    s.nama_lengkap,
    k.hubungan,
    k.nama AS nama_keluarga,
    k.pekerjaan
FROM siswa s
LEFT JOIN keluarga k ON s.id = k.id_siswa
WHERE s.id = 1;
```

### 3. Statistik Pendaftaran per Status
```sql
SELECT 
    status,
    COUNT(*) as jumlah
FROM pendaftaran
WHERE tahun_ajaran = '2024/2025'
GROUP BY status;
```

### 4. Siswa yang Daftar Ulang (Multi Tahun)
```sql
SELECT 
    s.nama_lengkap,
    COUNT(p.id_pendaftaran) as jumlah_pendaftaran,
    GROUP_CONCAT(p.tahun_ajaran) as tahun_ajaran_list
FROM siswa s
JOIN pendaftaran p ON s.id = p.id_siswa
GROUP BY s.id
HAVING COUNT(p.id_pendaftaran) > 1;
```

---

## 🚀 Migrasi Data

Semua data lama sudah otomatis dimigrasi:
- ✅ Data `orang_tua` → `keluarga` (hubungan: ayah/ibu)
- ✅ Data `wali` → `keluarga` (hubungan: wali)
- ✅ Data `siswa.status` → `pendaftaran.status`
- ✅ Data `siswa.tanggal_daftar` → `pendaftaran.tanggal_daftar`

---

## ⚠️ Breaking Changes

### API Endpoints yang Perlu Diupdate:

1. **POST /api/siswa/register**
   - Sekarang harus insert ke 2 tabel: `siswa` + `pendaftaran`
   - Tambahkan parameter `tahun_ajaran`

2. **GET /api/siswa**
   - Perlu JOIN dengan tabel `pendaftaran`
   - Filter berdasarkan `tahun_ajaran`

3. **GET /api/siswa/statistics**
   - Query dari tabel `pendaftaran` bukan `siswa`

4. **PUT /api/siswa/{id}/status**
   - Update `pendaftaran.status` bukan `siswa.status`

---

## 📝 TODO

- [ ] Update model `siswa_model.py`
- [ ] Buat model baru `pendaftaran_model.py`
- [ ] Buat model baru `keluarga_model.py`
- [ ] Update `siswa/service.py` untuk insert ke `pendaftaran`
- [ ] Update `siswa/routes.py` untuk JOIN dengan `pendaftaran`
- [ ] Update `siswa/schema.py` untuk response baru
- [ ] Update frontend untuk kirim `tahun_ajaran`
- [ ] Test semua endpoint

---

## 🎯 Keuntungan Struktur Baru

| Aspek | Sebelum | Sesudah |
|-------|---------|---------|
| Multi Tahun | ❌ Tidak bisa | ✅ Bisa |
| History | ❌ Hilang jika update | ✅ Tersimpan |
| Data Bersih | ❌ Campur master & proses | ✅ Terpisah jelas |
| Keluarga | ❌ 2 tabel terpisah | ✅ 1 tabel fleksibel |
| NIK Unik | ❌ Bisa duplikat | ✅ UNIQUE constraint |
| Tracking | ❌ Tidak ada | ✅ Ada (verified_by, verified_at) |

---

**Dibuat**: 2024
**Versi**: 2.0
**Status**: ✅ Implemented
