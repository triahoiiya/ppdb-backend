# API Migration Guide - V1 to V2

## 📋 Overview

API telah diupdate untuk menggunakan struktur database v2 dengan tabel `pendaftaran` dan `keluarga`.

**Perubahan Utama:**
- ✅ Endpoint V2 menggunakan `/api/siswa/*` (default)
- ✅ Endpoint V1 dipindah ke `/api/siswa/v1/*` (legacy)
- ✅ Data `status` sekarang di tabel `pendaftaran`
- ✅ Data orang tua & wali digabung di tabel `keluarga`

---

## 🔄 Endpoint Changes

### 1. POST /api/siswa/register

**V1 (Legacy):**
```json
{
  "siswa": {
    "nama_lengkap": "...",
    "nisn": "...",
    ...
  },
  "alamat": {...},
  "orang_tua": [
    {"jenis": "ayah", "nama": "..."},
    {"jenis": "ibu", "nama": "..."}
  ],
  "wali": {...},
  "prestasi": [...]
}
```

**V2 (New):**
```json
{
  "siswa": {
    "nama_lengkap": "...",
    "nisn": "...",
    ...
  },
  "alamat": {...},
  "keluarga": [
    {"hubungan": "ayah", "nama": "...", "no_hp": "..."},
    {"hubungan": "ibu", "nama": "...", "no_hp": "..."},
    {"hubungan": "wali", "nama": "...", "no_hp": "..."}
  ],
  "prestasi": [...],
  "tahun_ajaran": "2024/2025"
}
```

**Response V2:**
```json
{
  "message": "Pendaftaran berhasil",
  "id": 1,
  "id_pendaftaran": 1,
  "nomor_pendaftaran": "PPDB202420251",
  "nisn": "1234567890",
  "nama": "John Doe",
  "status": "pending",
  "tahun_ajaran": "2024/2025"
}
```

---

### 2. GET /api/siswa/statistics

**V1:**
```
GET /api/siswa/statistics
```

**V2 (with tahun_ajaran filter):**
```
GET /api/siswa/statistics?tahun_ajaran=2024/2025
```

**Response:**
```json
{
  "total": 100,
  "verified": 50,
  "pending": 30,
  "rejected": 20
}
```

---

### 3. GET /api/siswa (List)

**V1:**
```
GET /api/siswa?page=1&per_page=10&status=pending&search=john
```

**V2 (with tahun_ajaran):**
```
GET /api/siswa?page=1&per_page=10&status=pending&search=john&tahun_ajaran=2024/2025
```

**Response V2:**
```json
{
  "data": [
    {
      "id": 1,
      "nisn": "1234567890",
      "nama_lengkap": "John Doe",
      "jenis_kelamin": "L",
      "id_pendaftaran": 1,
      "nomor_pendaftaran": "PPDB202420251",
      "tahun_ajaran": "2024/2025",
      "tanggal_daftar": "2024-01-15 10:30:00",
      "status": "pending",
      "catatan": null
    }
  ],
  "total": 100,
  "page": 1,
  "per_page": 10,
  "total_pages": 10
}
```

---

### 4. GET /api/siswa/{id} (Detail)

**V1:**
```
GET /api/siswa/1
```

**V2 (with tahun_ajaran):**
```
GET /api/siswa/1?tahun_ajaran=2024/2025
```

**Response V2:**
```json
{
  "id": 1,
  "nisn": "1234567890",
  "nik": "1234567890123456",
  "nama_lengkap": "John Doe",
  "jenis_kelamin": "L",
  "agama": "Islam",
  "tempat_lahir": "Jakarta",
  "tanggal_lahir": "2010-01-15",
  "tinggi_badan": 150,
  "berat_badan": 45,
  "created_at": "2024-01-15 10:30:00",
  "pendaftaran": {
    "id_pendaftaran": 1,
    "nomor_pendaftaran": "PPDB202420251",
    "tahun_ajaran": "2024/2025",
    "tanggal_daftar": "2024-01-15 10:30:00",
    "status": "pending",
    "catatan": null
  },
  "alamat": {
    "alamat": "Jl. Merdeka No. 123",
    "rt": "001",
    "rw": "002",
    "desa": "Sukamaju",
    "kecamatan": "Cikarang",
    "kabupaten": "Bekasi",
    "provinsi": "Jawa Barat",
    "kode_pos": "17530",
    "jenis_alamat": "domisili"
  },
  "keluarga": [
    {
      "hubungan": "ayah",
      "nama": "Budi Santoso",
      "nik": "1234567890123456",
      "tahun_lahir": 1980,
      "pendidikan": "S1",
      "pekerjaan": "PNS",
      "penghasilan": 5000000.00,
      "no_hp": "081234567890"
    },
    {
      "hubungan": "ibu",
      "nama": "Siti Aminah",
      "nik": "1234567890123457",
      "tahun_lahir": 1982,
      "pendidikan": "SMA",
      "pekerjaan": "Ibu Rumah Tangga",
      "penghasilan": null,
      "no_hp": "081234567891"
    }
  ],
  "prestasi": [
    {
      "nama_prestasi": "Juara 1 Olimpiade Matematika",
      "tingkat": "Kabupaten",
      "tahun": 2023
    }
  ]
}
```

---

### 5. PUT /api/siswa/{id}/status ⭐ NEW

**Endpoint Baru untuk Update Status:**
```
PUT /api/siswa/1/status?tahun_ajaran=2024/2025
```

**Request Body:**
```json
{
  "status": "verified",
  "catatan": "Data lengkap dan valid"
}
```

**Response:**
```json
{
  "message": "Status berhasil diubah menjadi verified",
  "data": {
    "id_pendaftaran": 1,
    "id_siswa": 1,
    "status": "verified",
    "catatan": "Data lengkap dan valid",
    "verified_at": "2024-01-16 14:30:00"
  }
}
```

---

### 6. PATCH /api/siswa/{id}/verify

**V1:**
```
PATCH /api/siswa/1/verify
Body: {"catatan": "OK"}
```

**V2 (with tahun_ajaran):**
```
PATCH /api/siswa/1/verify?catatan=OK&tahun_ajaran=2024/2025
```

---

### 7. PATCH /api/siswa/{id}/reject

**V1:**
```
PATCH /api/siswa/1/reject
Body: {"catatan": "Data tidak lengkap"}
```

**V2 (with tahun_ajaran):**
```
PATCH /api/siswa/1/reject?catatan=Data%20tidak%20lengkap&tahun_ajaran=2024/2025
```

---

## 🔑 Key Differences

| Aspek | V1 | V2 |
|-------|----|----|
| **Status Location** | `siswa.status` | `pendaftaran.status` |
| **Tanggal Daftar** | `siswa.tanggal_daftar` | `pendaftaran.tanggal_daftar` |
| **Orang Tua** | `orang_tua` table (jenis: ayah/ibu) | `keluarga` table (hubungan: ayah/ibu/wali) |
| **Wali** | `wali` table (separate) | `keluarga` table (hubungan: wali) |
| **Multi Tahun** | ❌ Tidak support | ✅ Support via `tahun_ajaran` |
| **Nomor Pendaftaran** | ❌ Tidak ada | ✅ Auto-generated |
| **History** | ❌ Hilang jika update | ✅ Tersimpan per tahun |

---

## 📝 Frontend Changes Required

### 1. Update Form Pendaftaran

**Before:**
```javascript
const data = {
  siswa: {...},
  alamat: {...},
  orang_tua: [
    {jenis: "ayah", nama: "..."},
    {jenis: "ibu", nama: "..."}
  ],
  wali: {...}
};
```

**After:**
```javascript
const data = {
  siswa: {...},
  alamat: {...},
  keluarga: [
    {hubungan: "ayah", nama: "...", no_hp: "..."},
    {hubungan: "ibu", nama: "...", no_hp: "..."},
    {hubungan: "wali", nama: "...", no_hp: "..."}  // optional
  ],
  tahun_ajaran: "2024/2025"
};
```

### 2. Update Dashboard API Calls

**Before:**
```javascript
// Get statistics
const stats = await api.get('/siswa/statistics');

// Get list
const list = await api.get('/siswa?page=1&status=pending');

// Update status
await api.patch(`/siswa/${id}/verify`, {catatan: "OK"});
```

**After:**
```javascript
// Get statistics (with tahun filter)
const stats = await api.get('/siswa/statistics?tahun_ajaran=2024/2025');

// Get list (with tahun filter)
const list = await api.get('/siswa?page=1&status=pending&tahun_ajaran=2024/2025');

// Update status (new endpoint)
await api.put(`/siswa/${id}/status`, {
  status: "verified",
  catatan: "OK"
});
```

### 3. Update Response Handling

**Before:**
```javascript
const siswa = response.data;
console.log(siswa.status);  // from siswa table
console.log(siswa.tanggal_daftar);  // from siswa table
```

**After:**
```javascript
const siswa = response.data;
console.log(siswa.pendaftaran.status);  // from pendaftaran table
console.log(siswa.pendaftaran.tanggal_daftar);  // from pendaftaran table
console.log(siswa.pendaftaran.nomor_pendaftaran);  // NEW!
console.log(siswa.keluarga);  // array of ayah, ibu, wali
```

---

## ⚠️ Breaking Changes

1. **Response Structure Changed**
   - Status moved to `pendaftaran` object
   - Orang tua & wali merged into `keluarga` array

2. **New Required Field**
   - `tahun_ajaran` required in registration

3. **New Field in Response**
   - `nomor_pendaftaran` (auto-generated)
   - `id_pendaftaran` (new ID)

4. **Endpoint Paths**
   - V1 moved to `/api/siswa/v1/*`
   - V2 uses `/api/siswa/*`

---

## 🚀 Migration Steps

1. ✅ Database structure updated (done)
2. ✅ Backend models created (done)
3. ✅ Backend services created (done)
4. ✅ Backend routes created (done)
5. ⏳ Frontend form update (next)
6. ⏳ Frontend dashboard update (next)
7. ⏳ Testing (next)

---

## 📞 Support

Jika ada pertanyaan atau issue, silakan hubungi tim development.

**Last Updated**: 2024
**Version**: 2.0
