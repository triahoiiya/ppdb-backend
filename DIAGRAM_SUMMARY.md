# 📊 Summary Diagram - Fitur Baru

## 📁 File Diagram yang Tersedia

### 1. **ACTIVITY_DIAGRAM_FITUR_BARU.md**
Berisi Activity Diagram untuk:
- ✅ Kelola Tag Galeri (Tambah, Edit, Hapus)
- ✅ Formulir Pendaftaran dengan Cek Jadwal
- ✅ User Lihat Fasilitas dengan Filter Tag Dinamis

### 2. **SEQUENCE_DIAGRAM_FITUR_BARU.md**
Berisi Sequence Diagram untuk:
- ✅ Kelola Tag Galeri - Tambah Tag
- ✅ Kelola Tag Galeri - Edit Tag
- ✅ Kelola Tag Galeri - Hapus Tag
- ✅ Upload Foto dengan Tag Dinamis
- ✅ User Lihat Fasilitas dengan Filter Tag
- ✅ Formulir Pendaftaran - Cek Jadwal (Ditutup)
- ✅ Formulir Pendaftaran - Cek Jadwal (Dibuka)

---

## 🎯 Fitur yang Didokumentasikan

### A. Kelola Tag Galeri

**Deskripsi**: Admin dapat mengelola tag/kategori untuk galeri sekolah secara dinamis.

**Diagram**:
- **Activity Diagram**: Flow lengkap dari login → kelola tag → update UI
- **Sequence Diagram**: 
  - Tambah Tag: Admin → UI → API → Backend → Database
  - Edit Tag: Load data → Edit → Validasi → Update
  - Hapus Tag: Konfirmasi → Delete → Refresh UI

**Key Features**:
- Auto-generate slug dari nama tag
- Validasi duplikat berdasarkan slug
- Cascade update ke filter & dropdown
- Real-time UI update

---

### B. Formulir Pendaftaran dengan Cek Jadwal

**Deskripsi**: User dapat mendaftar PPDB dengan pengecekan jadwal otomatis.

**Diagram**:
- **Activity Diagram**: Flow dari buka halaman → cek jadwal → tampilkan form/pesan
- **Sequence Diagram**:
  - Jadwal Ditutup: Fetch jadwal → Tampilkan pesan
  - Jadwal Dibuka: Fetch jadwal → Tampilkan form → Submit → Save data

**Key Features**:
- Cek jadwal otomatis saat load halaman
- Conditional render (form vs pesan)
- Multi-step form dengan validasi
- Multi-table insert (siswa, alamat, keluarga, prestasi)

---

### C. User Lihat Fasilitas dengan Filter Tag

**Deskripsi**: User dapat melihat fasilitas sekolah dengan filter tag dinamis.

**Diagram**:
- **Activity Diagram**: Load data → Tampilkan filter → User klik tag → Filter galeri
- **Sequence Diagram**: Parallel fetch (galeri + tags) → Render → Filter logic

**Key Features**:
- Filter tag dinamis dari database
- Parallel data fetching
- Client-side filtering
- Smooth transition

---

## 📊 Cara Membaca Diagram

### Activity Diagram:
- **Start (Hijau)**: Titik awal flow
- **End (Merah)**: Titik akhir flow
- **Decision (Diamond)**: Percabangan kondisi
- **Process (Rectangle)**: Aksi/proses
- **Database (Cylinder)**: Operasi database
- **Error (Merah)**: Error handling
- **Success (Hijau)**: Success state

### Sequence Diagram:
- **Actor**: User/Admin
- **Participant**: Component/Layer (UI, API, Backend, Model, DB)
- **Arrow (→)**: Request/Call
- **Dashed Arrow (-->)**: Response/Return
- **Note**: Keterangan tambahan
- **Alt/Else**: Conditional flow
- **Loop**: Iterasi
- **Par**: Parallel execution

---

## 🔗 Relasi Antar Diagram

### Kelola Tag Galeri:
```
Activity Diagram (High-level flow)
    ↓
Sequence Diagram - Tambah Tag (Detail interaction)
Sequence Diagram - Edit Tag (Detail interaction)
Sequence Diagram - Hapus Tag (Detail interaction)
    ↓
Upload Foto dengan Tag (Usage)
    ↓
User Lihat Fasilitas (End-user view)
```

### Formulir Pendaftaran:
```
Activity Diagram (High-level flow)
    ↓
Sequence Diagram - Jadwal Ditutup (Scenario 1)
Sequence Diagram - Jadwal Dibuka (Scenario 2)
```

---

## 🛠️ Teknologi Stack

### Frontend:
- **Framework**: React 18
- **Router**: React Router v6
- **HTTP Client**: Axios
- **State**: useState, useEffect
- **Styling**: Tailwind CSS

### Backend:
- **Framework**: FastAPI
- **ORM**: SQLAlchemy
- **Validation**: Pydantic
- **Language**: Python 3.12

### Database:
- **DBMS**: MySQL 8.0
- **Tables**: 
  - tag_galeri (new)
  - galeri_sekolah
  - siswa
  - alamat
  - keluarga
  - prestasi
  - jadwal

---

## 📝 API Endpoints

### Tag Galeri:
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/konten/tag-galeri` | Get all active tags |
| POST | `/api/konten/tag-galeri` | Create new tag |
| PUT | `/api/konten/tag-galeri/:id` | Update tag |
| DELETE | `/api/konten/tag-galeri/:id` | Delete tag |

### Galeri:
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/konten/galeri?kategori=...` | Get galeri by kategori |
| POST | `/api/konten/galeri` | Upload foto |
| DELETE | `/api/konten/galeri/:id` | Delete foto |

### Jadwal & Pendaftaran:
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/siswa/jadwal?tahun_ajaran=...` | Get jadwal status |
| POST | `/api/siswa/register` | Submit pendaftaran |

---

## 🎨 UI Flow

### Admin - Kelola Tag:
```
Dashboard → Galeri Sekolah → [Kelola Tag] → Modal
    ↓
[Tambah Tag] → Form → [Tambah] → Success
[Edit Tag] → Form → [Update] → Success
[Hapus Tag] → Confirm → [Ya] → Success
    ↓
Filter & Dropdown Updated
```

### User - Pendaftaran:
```
Beranda → [PPDB] → /pendaftaran
    ↓
Cek Jadwal
    ↓
├─ Ditutup → Pesan + Tanggal → [Kembali]
└─ Dibuka → Form 4 Step → Submit → Success
```

### User - Fasilitas:
```
Beranda → [Fasilitas] → /fasilitas
    ↓
Load Galeri + Tags
    ↓
[Semua] [Lab] [UKS] [Perpustakaan] ...
    ↓
Klik Tag → Filter → Tampilkan Hasil
```

---

## 📈 Data Flow

### Tag Galeri:
```
Admin Input (nama, urutan)
    ↓
Generate Slug (backend)
    ↓
Validate Duplicate
    ↓
Save to Database
    ↓
Return to Frontend
    ↓
Update UI (filter, dropdown)
```

### Pendaftaran:
```
User Input (4 steps)
    ↓
Build Payload (frontend)
    ↓
Validate (backend)
    ↓
Save to Multiple Tables
    ↓
Return Success
    ↓
Show Success Page
```

---

## 🔐 Security & Validation

### Tag Galeri:
- ✅ Admin authentication required
- ✅ Slug auto-sanitize (remove special chars)
- ✅ Duplicate validation
- ✅ Input validation (nama tidak boleh kosong)

### Pendaftaran:
- ✅ Jadwal validation (is_open check)
- ✅ Multi-step validation
- ✅ NIK format validation (16 digit)
- ✅ Required fields validation
- ✅ Data sanitization

---

## 📚 Dokumentasi Terkait

### Fitur Tag Galeri:
- `FITUR_TAG_GALERI.md` - Dokumentasi lengkap
- `SUMMARY_TAG_GALERI.md` - Summary implementasi
- `TESTING_TAG_GALERI.md` - Testing guide
- `COMMANDS_TAG_GALERI.md` - Quick commands

### Diagram Lainnya:
- `ACTIVITY_DIAGRAM_LENGKAP.md` - Activity diagram fitur lama
- `SEQUENCE_DIAGRAM.md` - Sequence diagram fitur lama

---

## ✅ Checklist Diagram

- [x] Activity Diagram - Kelola Tag Galeri
- [x] Activity Diagram - Formulir Pendaftaran
- [x] Activity Diagram - User Lihat Fasilitas
- [x] Sequence Diagram - Tambah Tag
- [x] Sequence Diagram - Edit Tag
- [x] Sequence Diagram - Hapus Tag
- [x] Sequence Diagram - Upload Foto dengan Tag
- [x] Sequence Diagram - User Lihat Fasilitas
- [x] Sequence Diagram - Pendaftaran (Ditutup)
- [x] Sequence Diagram - Pendaftaran (Dibuka)

---

## 🎯 Next Steps

1. **Review Diagram**: Pastikan flow sudah sesuai dengan implementasi
2. **Update Jika Ada Perubahan**: Jika ada perubahan fitur, update diagram
3. **Gunakan untuk Dokumentasi**: Diagram bisa digunakan untuk:
   - Onboarding developer baru
   - Presentasi ke stakeholder
   - Technical documentation
   - Bug fixing reference

---

**Last Updated**: May 20, 2026
**Version**: 1.0.0
**Status**: ✅ Complete
