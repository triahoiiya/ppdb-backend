# 📢 Fitur Running Text (Pengumuman)

## Overview
Fitur running text untuk menampilkan pengumuman penting di bagian atas website (di bawah navbar). Admin dapat mengelola pengumuman melalui dashboard.

## Fitur Utama

### 1. Running Text Otomatis
- ✅ Ditampilkan di semua halaman public (Beranda, Pendaftaran, Cek Hasil)
- ✅ Animasi berjalan dari kanan ke kiri
- ✅ Menggabungkan semua pengumuman aktif dengan separator "•"
- ✅ Otomatis hilang jika tidak ada pengumuman aktif
- ✅ Tidak menampilkan "undefined" atau error

### 2. Kelola Pengumuman (Admin)
- ✅ Tambah pengumuman baru
- ✅ Edit pengumuman
- ✅ Hapus pengumuman
- ✅ Toggle aktif/nonaktif
- ✅ Atur urutan tampilan
- ✅ Pilih icon dan tipe

## Database Structure

### Tabel: `pengumuman`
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

## API Endpoints

### 1. Get Pengumuman (Public)
```
GET /api/pengumuman/
Query Params:
  - active_only: boolean (default: true)

Response:
{
  "data": [
    {
      "id": 1,
      "judul": "Pendaftaran Dibuka",
      "pesan": "Pendaftaran PPDB telah dibuka!",
      "tipe": "info",
      "icon": "📢",
      "is_active": true,
      "urutan": 1
    }
  ]
}
```

### 2. Create Pengumuman (Admin)
```
POST /api/pengumuman/
Body:
{
  "judul": "string",
  "pesan": "string",
  "tipe": "info|warning|success|danger",
  "icon": "📢",
  "is_active": true,
  "urutan": 0
}
```

### 3. Update Pengumuman (Admin)
```
PUT /api/pengumuman/{id}
Body: (semua field optional)
{
  "judul": "string",
  "pesan": "string",
  "tipe": "info|warning|success|danger",
  "icon": "📢",
  "is_active": true,
  "urutan": 0
}
```

### 4. Delete Pengumuman (Admin)
```
DELETE /api/pengumuman/{id}
```

## Frontend Components

### 1. RunningText.jsx
- Fetch pengumuman aktif dari API
- Filter data yang valid (tidak kosong)
- Return `null` jika tidak ada data
- Animasi CSS untuk efek berjalan

### 2. KelolaPengumuman.jsx
- UI admin untuk CRUD pengumuman
- Toggle aktif/nonaktif dengan satu klik
- Modal form untuk tambah/edit
- Konfirmasi sebelum hapus

## Setup & Installation

### 1. Buat Tabel Database
```bash
python scripts/create_pengumuman.py
```

### 2. Restart Backend
```bash
# Backend akan auto-reload jika menggunakan --reload
uvicorn main:app --reload
```

### 3. Test di Browser
```bash
# Frontend
cd frontend
npm run dev
```

## Testing

### Test 1: API Endpoint
```bash
python test_pengumuman_api.py
```

### Test 2: Running Text Kosong
```bash
python test_pengumuman_kosong.py
```
Kemudian buka browser dan pastikan running text tidak muncul.

### Test 3: UI Admin
1. Login sebagai admin
2. Klik menu "Pengumuman" di sidebar
3. Tambah pengumuman baru
4. Cek di halaman Beranda apakah muncul
5. Nonaktifkan pengumuman
6. Cek lagi di Beranda (harus hilang)

## Icon Options
- 📢 Info umum
- ⚠️ Peringatan
- ✅ Sukses/Konfirmasi
- 📋 Informasi
- 🎉 Pengumuman spesial
- 📣 Pengumuman penting
- ℹ️ Info detail
- 🔔 Notifikasi

## Tipe Pengumuman
- `info` - Informasi umum (biru)
- `warning` - Peringatan (kuning)
- `success` - Sukses (hijau)
- `danger` - Bahaya/Urgent (merah)

## Troubleshooting

### Running text menampilkan "undefined"
✅ SUDAH DIPERBAIKI dengan validasi:
```javascript
const validAnnouncements = data.filter(a => 
  a && a.pesan && a.pesan.trim() !== ''
);
```

### Running text tidak hilang saat tidak ada data
✅ SUDAH DIPERBAIKI dengan:
```javascript
if (loading || announcements.length === 0) {
  return null;
}
```

### Backend error: Table doesn't exist
```bash
python scripts/create_pengumuman.py
```

### Model tidak terdaftar
Pastikan di `main.py` ada import:
```python
from app.db.models.pengumuman_model import Pengumuman
```

## File Structure
```
app/
├── db/models/
│   └── pengumuman_model.py       # Model SQLAlchemy
├── modules/pengumuman/
│   ├── routes.py                 # API endpoints
│   └── __init__.py
└── api/
    └── router.py                 # Route registration

frontend/src/
├── components/
│   └── RunningText.jsx           # Komponen running text
├── pages/
│   └── KelolaPengumuman.jsx      # UI admin
└── styles/
    ├── running-text.css          # Style running text
    └── kelola-pengumuman.css     # Style admin UI

scripts/
└── create_pengumuman.py          # Setup database

test_pengumuman_api.py            # Test API
test_pengumuman_kosong.py         # Test kosong
```

## Status
✅ Database: Tabel dibuat dengan sample data
✅ Backend: Model & API endpoints lengkap
✅ Frontend: Running text dengan validasi
✅ Admin UI: CRUD lengkap
✅ Testing: Script test tersedia
✅ Fix: "undefined" sudah diperbaiki
✅ Fix: Auto-hide saat kosong

## Next Steps (Optional)
- [ ] Tambah fitur jadwal tampil (mulai & selesai)
- [ ] Tambah preview sebelum publish
- [ ] Tambah kategori pengumuman
- [ ] Export/import pengumuman
- [ ] History perubahan
