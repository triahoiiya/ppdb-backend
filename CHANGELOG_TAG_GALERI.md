# 📝 Changelog - Fitur Tag Galeri Dinamis

## [1.0.0] - 2026-05-20

### ✨ Added
- **Database**: Tabel `tag_galeri` dengan kolom id, nama, slug, urutan, is_active, created_at, updated_at
- **Model**: Class `TagGaleri` di `app/db/models/konten_model.py`
- **API Endpoints**:
  - `GET /api/konten/tag-galeri` - Ambil semua tag aktif
  - `POST /api/konten/tag-galeri` - Buat tag baru
  - `PUT /api/konten/tag-galeri/{tag_id}` - Update tag
  - `DELETE /api/konten/tag-galeri/{tag_id}` - Hapus tag
- **Frontend API Service**: 4 fungsi baru di `api.js` untuk CRUD tag
- **Admin UI**: Modal "Kelola Tag" di halaman KelolaGaleri dengan:
  - Form tambah/edit tag
  - Daftar tag dengan tombol edit/hapus
  - Filter tag dinamis
  - Dropdown kategori dinamis saat upload foto
- **Public UI**: Filter tag dinamis di halaman Fasilitas
- **Setup Script**: `create_tag_galeri_table.py` untuk setup database
- **Documentation**:
  - `FITUR_TAG_GALERI.md` - Dokumentasi lengkap
  - `SUMMARY_TAG_GALERI.md` - Summary implementasi
  - `TESTING_TAG_GALERI.md` - Testing guide
  - `README_TAG_GALERI.md` - Quick reference
  - `DIAGRAM_TAG_GALERI.md` - Visual diagrams
  - `CHANGELOG_TAG_GALERI.md` - This file

### 🔧 Changed
- **KelolaGaleri.jsx**: 
  - Hapus hardcoded `KATEGORI` array
  - Fetch tag dari API
  - Render filter dan dropdown dinamis
  - Tambah state management untuk tag
- **Fasilitas.jsx**:
  - Hapus hardcoded `CATEGORIES` array
  - Fetch tag dari API
  - Render filter dinamis

### 🗑️ Removed
- Hardcoded kategori array di KelolaGaleri.jsx
- Hardcoded categories array di Fasilitas.jsx

### 🐛 Fixed
- N/A (Initial release)

### 🔒 Security
- Validasi duplikat tag berdasarkan slug
- Auto-sanitize nama tag untuk generate slug
- Admin-only access untuk CRUD tag

### 📊 Database Changes
```sql
-- New table
CREATE TABLE tag_galeri (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100) NOT NULL UNIQUE,
    slug VARCHAR(100) NOT NULL UNIQUE,
    urutan INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_urutan (urutan)
);

-- Default data (7 tags)
INSERT INTO tag_galeri (nama, slug, urutan) VALUES
('Lab', 'lab', 1),
('Ruang Komputer', 'ruang-komputer', 2),
('UKS', 'uks', 3),
('Perpustakaan', 'perpustakaan', 4),
('Mushola', 'mushola', 5),
('Kantin', 'kantin', 6),
('Ruang Kelas', 'ruang-kelas', 7);
```

### 📈 Performance
- Fetch tag dan galeri secara parallel menggunakan `Promise.all()`
- Index pada kolom `urutan` untuk sorting cepat
- Caching tag di frontend state

### 🎨 UI/UX Improvements
- Modal modern dengan backdrop blur
- Smooth transitions pada filter
- Inline form untuk tambah tag cepat
- Visual feedback saat edit/hapus tag
- Responsive design untuk mobile

### 🧪 Testing
- ✅ API endpoints tested
- ✅ CRUD operations tested
- ✅ Frontend integration tested
- ✅ Filter functionality tested
- ✅ Slug generation tested
- ✅ Duplicate validation tested

### 📦 Dependencies
No new dependencies added. Uses existing:
- SQLAlchemy (backend ORM)
- FastAPI (backend framework)
- React (frontend framework)
- Axios (HTTP client)

### 🚀 Deployment Notes
1. Run `create_tag_galeri_table.py` before deployment
2. No migration needed for existing data
3. Backward compatible with existing galeri data
4. No breaking changes

### 👥 Contributors
- Implementation: Kiro AI Assistant
- Review: Triah

### 📝 Notes
- Tag "umum" tetap ada sebagai fallback category
- Menghapus tag tidak menghapus foto yang menggunakan tag tersebut
- Slug auto-generate dari nama tag (lowercase, replace spaces with dash)
- Tag sorting berdasarkan kolom `urutan` (ascending)

---

## Future Enhancements (Roadmap)

### [1.1.0] - Planned
- [ ] Tag icon upload
- [ ] Tag color picker
- [ ] Bulk operations (delete, reorder)
- [ ] Tag statistics (jumlah foto per tag)
- [ ] Drag & drop reorder

### [1.2.0] - Planned
- [ ] Tag groups/categories
- [ ] Tag search/filter
- [ ] Tag import/export
- [ ] Tag usage analytics

### [2.0.0] - Planned
- [ ] Multi-tag per foto
- [ ] Tag hierarchy (parent-child)
- [ ] Tag suggestions based on foto content
- [ ] Tag auto-complete

---

## Version History

| Version | Date | Description |
|---------|------|-------------|
| 1.0.0 | 2026-05-20 | Initial release with full CRUD functionality |

---

**Maintained by**: Development Team
**Last Updated**: May 20, 2026
