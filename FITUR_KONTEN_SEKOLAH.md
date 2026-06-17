# 📄 Fitur Konten Sekolah (CMS)

## Overview
Sistem Content Management System (CMS) untuk mengelola konten informasi sekolah yang ditampilkan di website. Terdiri dari 4 kategori: Profil Sekolah, Visi & Misi, Struktur Guru, dan Fasilitas.

## Fitur Utama

### 1. Halaman Public (User)
- ✅ Profil Sekolah - `/profil/profil`
- ✅ Visi & Misi - `/profil/visi-misi`
- ✅ Struktur Guru - `/profil/struktur-guru`
- ✅ Fasilitas - `/profil/fasilitas`
- ✅ Link di footer Beranda
- ✅ Tampilan card dengan judul dan konten
- ✅ Support gambar (opsional)
- ✅ Auto format paragraf (line break)

### 2. Halaman Admin
- ✅ Kelola semua konten dari satu halaman
- ✅ Filter by kategori
- ✅ Tambah konten baru
- ✅ Edit konten
- ✅ Hapus konten
- ✅ Toggle aktif/nonaktif
- ✅ Atur urutan tampilan

## Database Structure

### Tabel: `konten_sekolah`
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

## API Endpoints

### 1. Get Konten List (Public)
```
GET /api/konten/
Query Params:
  - kategori: profil|visi_misi|struktur_guru|fasilitas (optional)
  - active_only: boolean (default: true)

Response:
{
  "data": [
    {
      "id": 1,
      "kategori": "profil",
      "judul": "Tentang Sekolah Kami",
      "konten": "SD Negeri 1 Contoh adalah...",
      "gambar_url": null,
      "urutan": 1,
      "is_active": true
    }
  ]
}
```

### 2. Get Konten Detail (Public)
```
GET /api/konten/{id}

Response:
{
  "data": {
    "id": 1,
    "kategori": "profil",
    "judul": "Tentang Sekolah Kami",
    "konten": "...",
    "gambar_url": null,
    "urutan": 1,
    "is_active": true
  }
}
```

### 3. Create Konten (Admin)
```
POST /api/konten/
Body:
{
  "kategori": "profil",
  "judul": "string",
  "konten": "string",
  "gambar_url": "string (optional)",
  "urutan": 0,
  "is_active": true
}
```

### 4. Update Konten (Admin)
```
PUT /api/konten/{id}
Body: (semua field optional)
{
  "judul": "string",
  "konten": "string",
  "gambar_url": "string",
  "urutan": 0,
  "is_active": true
}
```

### 5. Delete Konten (Admin)
```
DELETE /api/konten/{id}
```

## Frontend Routes

### Public Pages
- `/profil/profil` - Profil Sekolah
- `/profil/visi-misi` - Visi & Misi
- `/profil/struktur-guru` - Struktur Guru
- `/profil/fasilitas` - Fasilitas

### Admin Page
- `/kelola-konten` - Kelola semua konten

## Kategori Konten

### 1. Profil Sekolah (`profil`)
- Tentang sekolah
- Sejarah
- Prestasi
- dll

### 2. Visi & Misi (`visi_misi`)
- Visi sekolah
- Misi sekolah
- Tujuan pendidikan

### 3. Struktur Guru (`struktur_guru`)
- Kepala Sekolah
- Wakil Kepala Sekolah
- Guru-guru
- Staff

### 4. Fasilitas (`fasilitas`)
- Ruang kelas
- Perpustakaan
- Lab komputer
- Lapangan olahraga
- dll

## Setup & Installation

### 1. Buat Tabel Database
```bash
python scripts/create_konten_sekolah.py
```

### 2. Restart Backend
Backend akan auto-reload jika menggunakan `--reload`:
```bash
uvicorn main:app --reload
```

### 3. Test di Browser
```bash
cd frontend
npm run dev
```

## Cara Menggunakan

### Untuk Admin:
1. Login ke dashboard
2. Klik menu "Kelola Konten" di sidebar
3. Pilih kategori atau lihat semua
4. Klik "Tambah Konten" untuk membuat konten baru
5. Isi form:
   - Kategori: Pilih kategori
   - Judul: Judul konten
   - Konten: Isi konten (gunakan Enter untuk paragraf baru)
   - URL Gambar: Link gambar (opsional)
   - Urutan: Urutan tampilan (0 = paling atas)
   - Aktifkan: Centang untuk langsung publish
6. Klik "Tambah" atau "Update"

### Untuk Edit:
1. Klik tombol ✏️ pada konten yang ingin diedit
2. Ubah data yang diperlukan
3. Klik "Update"

### Untuk Hapus:
1. Klik tombol 🗑️ pada konten yang ingin dihapus
2. Konfirmasi penghapusan

### Untuk Toggle Aktif/Nonaktif:
1. Klik tombol 👁️ untuk toggle status
2. Konten nonaktif tidak akan muncul di halaman public

### Untuk User (Public):
1. Buka halaman Beranda
2. Scroll ke bagian footer
3. Klik link di kolom "Profil":
   - Profil Sekolah
   - Visi & Misi
   - Struktur Guru
   - Fasilitas
4. Lihat konten yang ditampilkan

## File Structure
```
app/
├── db/models/
│   └── konten_model.py           # Model SQLAlchemy
├── modules/konten/
│   ├── routes.py                 # API endpoints
│   └── __init__.py
└── api/
    └── router.py                 # Route registration

frontend/src/
├── pages/
│   ├── ProfilSekolah.jsx         # Halaman public
│   └── KelolaKonten.jsx          # Halaman admin
└── styles/
    ├── profil-sekolah.css        # Style public
    └── kelola-konten.css         # Style admin

scripts/
└── create_konten_sekolah.py      # Setup database
```

## Sample Data
Script akan membuat 11 konten sample:
- 2 konten Profil Sekolah
- 2 konten Visi & Misi
- 3 konten Struktur Guru
- 4 konten Fasilitas

## Tips & Best Practices

### 1. Menulis Konten
- Gunakan paragraf pendek untuk readability
- Tekan Enter untuk membuat paragraf baru
- Gunakan bahasa yang jelas dan mudah dipahami

### 2. Gambar
- Gunakan URL gambar yang valid (https://)
- Ukuran gambar maksimal 400px tinggi (auto-resize)
- Format yang didukung: JPG, PNG, WebP

### 3. Urutan
- Urutan 0 = paling atas
- Urutan 1, 2, 3... = urutan berikutnya
- Gunakan urutan yang konsisten

### 4. Status Aktif
- Hanya konten aktif yang muncul di public
- Gunakan nonaktif untuk draft atau konten sementara

## Troubleshooting

### Konten tidak muncul di halaman public
- Pastikan konten sudah diaktifkan (is_active = true)
- Cek kategori sudah benar
- Refresh halaman browser

### Error saat create/update
- Pastikan semua field required terisi
- Cek URL gambar valid (jika diisi)
- Cek koneksi database

### Backend error: Table doesn't exist
```bash
python scripts/create_konten_sekolah.py
```

### Model tidak terdaftar
Pastikan di `main.py` ada import:
```python
from app.db.models.konten_model import KontenSekolah
```

## Status
✅ Database: Tabel dibuat dengan 11 sample data
✅ Backend: Model & API endpoints lengkap
✅ Frontend Public: Halaman profil dengan 4 kategori
✅ Frontend Admin: CRUD lengkap dengan filter
✅ Routes: Semua routes terdaftar
✅ Integration: Link di footer Beranda
✅ Dashboard: Menu "Kelola Konten" ditambahkan

## Next Steps (Optional)
- [ ] Upload gambar langsung (file upload)
- [ ] Rich text editor (bold, italic, list)
- [ ] Preview sebelum publish
- [ ] Duplicate konten
- [ ] Export/import konten
- [ ] History perubahan
- [ ] Multi-language support
