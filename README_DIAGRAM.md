# 📊 Dokumentasi Diagram - Sistem PPDB

## 📁 File Diagram yang Tersedia

### ✅ Diagram Sederhana (Recommended)
1. **ACTIVITY_DIAGRAM_SIMPLE.md** - Activity diagram versi sederhana
2. **SEQUENCE_DIAGRAM_SIMPLE.md** - Sequence diagram versi sederhana

### 📚 Diagram Lengkap (Detail)
3. **ACTIVITY_DIAGRAM_FITUR_BARU.md** - Activity diagram versi detail
4. **SEQUENCE_DIAGRAM_FITUR_BARU.md** - Sequence diagram versi detail

---

## 🎯 Fitur yang Didokumentasikan

### 1. Kelola Tag Galeri (Admin)
**Deskripsi**: Admin dapat mengelola tag/kategori untuk galeri sekolah

**Diagram**:
- Activity Diagram: Flow dari login → kelola tag → CRUD → update UI
- Sequence Diagram: Interaksi Admin → Frontend → Backend → Database

**Fitur Utama**:
- Tambah tag baru
- Edit tag existing
- Hapus tag
- Auto-generate slug
- Validasi duplikat

---

### 2. Formulir Pendaftaran dengan Cek Jadwal
**Deskripsi**: User dapat mendaftar PPDB dengan pengecekan jadwal otomatis

**Diagram**:
- Activity Diagram: Flow dari akses halaman → cek jadwal → tampilkan form/pesan
- Sequence Diagram: 
  - Scenario 1: Jadwal Ditutup
  - Scenario 2: Jadwal Dibuka

**Fitur Utama**:
- Cek jadwal otomatis
- Conditional render (form vs pesan)
- Multi-step form (4 steps)
- Submit dan simpan data

---

### 3. Upload Foto dengan Tag Dinamis
**Deskripsi**: Admin upload foto galeri dengan memilih tag dari database

**Diagram**:
- Sequence Diagram: Load tags → Upload foto → Simpan dengan kategori

**Fitur Utama**:
- Dropdown tag dinamis
- Upload file foto
- Simpan dengan kategori (slug tag)

---

## 📖 Cara Membaca Diagram

### Activity Diagram:
```
● Start          = Titik awal
┌─────┐
│ Box │          = Proses/Aksi
└─────┘
   ┌─┴─┐
   │ ? │         = Decision/Percabangan
   └─┬─┘
● END            = Titik akhir
```

### Sequence Diagram:
```
Actor → Frontend     = Request/Call
Frontend ← Backend   = Response/Return
|                    = Lifeline
```

---

## 🔗 Relasi Antar Fitur

```
Kelola Tag Galeri (Admin)
    ↓
Upload Foto dengan Tag (Admin)
    ↓
User Lihat Fasilitas dengan Filter Tag (Public)
```

```
Cek Jadwal Pendaftaran
    ↓
├─ Ditutup → Tampilkan Pesan
└─ Dibuka → Tampilkan Formulir → Submit
```

---

## 🛠️ Teknologi

### Frontend:
- React 18
- React Router v6
- Axios
- Tailwind CSS

### Backend:
- FastAPI
- SQLAlchemy
- Python 3.12

### Database:
- MySQL 8.0
- Tables: tag_galeri, galeri_sekolah, siswa, alamat, keluarga, prestasi, jadwal

---

## 📝 API Endpoints

### Tag Galeri:
- `GET /api/konten/tag-galeri` - Get all tags
- `POST /api/konten/tag-galeri` - Create tag
- `PUT /api/konten/tag-galeri/:id` - Update tag
- `DELETE /api/konten/tag-galeri/:id` - Delete tag

### Galeri:
- `GET /api/konten/galeri?kategori=...` - Get galeri
- `POST /api/konten/galeri` - Upload foto

### Jadwal & Pendaftaran:
- `GET /api/siswa/jadwal?tahun_ajaran=...` - Get jadwal
- `POST /api/siswa/register` - Submit pendaftaran

---

## 🎨 UI Flow

### Admin - Kelola Tag:
```
Dashboard → Galeri Sekolah → [Kelola Tag] → Modal
    ↓
[Tambah] / [Edit] / [Hapus]
    ↓
Success → Refresh UI
```

### User - Pendaftaran:
```
Beranda → [PPDB] → /pendaftaran
    ↓
Cek Jadwal
    ↓
├─ Ditutup → Pesan
└─ Dibuka → Form 4 Step → Submit → Success
```

---

## 📊 Data Flow

### Tag Galeri:
```
Input (nama, urutan)
    ↓
Generate Slug
    ↓
Validate Duplicate
    ↓
Save to Database
    ↓
Update UI
```

### Pendaftaran:
```
User Input (4 steps)
    ↓
Build Payload
    ↓
Validate
    ↓
Save to Multiple Tables
    ↓
Show Success
```

---

## ✅ Checklist Diagram

### Activity Diagram:
- [x] Kelola Tag Galeri
- [x] Formulir Pendaftaran dengan Cek Jadwal

### Sequence Diagram:
- [x] Tambah Tag
- [x] Pendaftaran (Ditutup)
- [x] Pendaftaran (Dibuka)
- [x] Upload Foto dengan Tag

---

## 📚 Dokumentasi Terkait

### Fitur Tag Galeri:
- `FITUR_TAG_GALERI.md` - Dokumentasi lengkap
- `SUMMARY_TAG_GALERI.md` - Summary implementasi
- `TESTING_TAG_GALERI.md` - Testing guide
- `COMMANDS_TAG_GALERI.md` - Quick commands
- `DIAGRAM_TAG_GALERI.md` - Visual diagrams

### Diagram Lainnya:
- `ACTIVITY_DIAGRAM_LENGKAP.md` - Activity diagram fitur lama
- `SEQUENCE_DIAGRAM.md` - Sequence diagram fitur lama

---

## 🎯 Penggunaan Diagram

### Untuk Developer:
- Memahami flow aplikasi
- Reference saat coding
- Debugging

### Untuk QA/Tester:
- Membuat test case
- Memahami expected behavior
- Testing flow

### Untuk Project Manager:
- Presentasi ke stakeholder
- Planning & estimation
- Documentation

### Untuk Onboarding:
- Training developer baru
- Memahami sistem secara cepat

---

**Last Updated**: May 20, 2026
**Version**: 1.0.0
**Status**: ✅ Complete
