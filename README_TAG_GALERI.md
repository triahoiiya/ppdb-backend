# 🏷️ Fitur Tag Galeri Dinamis - Quick Reference

## 📌 Overview
Fitur ini memungkinkan admin mengelola tag/kategori galeri sekolah secara dinamis. Tag yang dibuat akan otomatis muncul sebagai filter di halaman Fasilitas.

## 🚀 Quick Start

### 1. Setup (First Time Only)
```bash
cd c:\Users\Triah\OneDrive\Desktop\ppdb1\ppdb
python create_tag_galeri_table.py
```

### 2. Akses Fitur
- **Admin**: Login → Dashboard → Galeri Sekolah → Klik "🏷️ Kelola Tag"
- **Public**: Buka halaman Fasilitas → Lihat filter tag di bawah header

## 📁 Files Modified

### Backend:
- `app/db/models/konten_model.py` - Model TagGaleri
- `app/modules/konten/routes.py` - API endpoints
- `create_tag_galeri_table.py` - Setup script

### Frontend:
- `frontend/src/services/api.js` - API service
- `frontend/src/pages/KelolaGaleri.jsx` - Admin UI
- `frontend/src/pages/Fasilitas.jsx` - Public UI

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/konten/tag-galeri` | Get all tags |
| POST | `/api/konten/tag-galeri` | Create tag |
| PUT | `/api/konten/tag-galeri/{id}` | Update tag |
| DELETE | `/api/konten/tag-galeri/{id}` | Delete tag |

## 💡 Usage Examples

### Admin - Tambah Tag:
1. Klik "🏷️ Kelola Tag"
2. Isi nama: "Lapangan"
3. Isi urutan: 8
4. Klik "Tambah"
5. ✅ Tag muncul di filter

### Admin - Upload Foto dengan Tag:
1. Klik "+ Upload Foto"
2. Pilih foto
3. Isi judul
4. Pilih kategori dari dropdown (tag yang sudah dibuat)
5. Klik "Upload"

### User - Filter Foto:
1. Buka halaman Fasilitas
2. Klik tombol tag (contoh: "Lab")
3. Foto ter-filter berdasarkan tag

## 🎯 Features

✅ CRUD tag galeri (Create, Read, Update, Delete)
✅ Auto-generate slug dari nama tag
✅ Validasi duplikat tag
✅ Sorting tag berdasarkan urutan
✅ Filter dinamis di halaman Fasilitas
✅ Dropdown kategori dinamis saat upload foto
✅ UI modern dengan modal

## 📚 Documentation

- **Full Documentation**: `FITUR_TAG_GALERI.md`
- **Implementation Summary**: `SUMMARY_TAG_GALERI.md`
- **Testing Guide**: `TESTING_TAG_GALERI.md`
- **Quick Reference**: `README_TAG_GALERI.md` (this file)

## 🐛 Troubleshooting

### Tag tidak muncul?
- Refresh halaman
- Cek console browser
- Pastikan API running

### Error saat tambah tag?
- Cek nama tag tidak duplikat
- Pastikan sudah login sebagai admin

### Foto tidak ter-filter?
- Pastikan kategori foto sesuai dengan slug tag
- Contoh: Tag "Lab" → slug "lab" → kategori foto harus "lab"

## 📞 Support

Jika ada pertanyaan atau issue:
1. Cek dokumentasi lengkap di `FITUR_TAG_GALERI.md`
2. Cek testing guide di `TESTING_TAG_GALERI.md`
3. Cek console browser untuk error message

## ✨ Status: COMPLETED 🎉

Fitur sudah 100% selesai dan siap digunakan!

---

**Last Updated**: May 20, 2026
**Version**: 1.0.0
