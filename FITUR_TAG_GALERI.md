# Fitur Tag Galeri Dinamis

## 📋 Deskripsi
Fitur ini memungkinkan admin untuk mengelola tag/kategori galeri sekolah secara dinamis melalui dashboard admin. Tag yang dibuat akan otomatis muncul sebagai filter di halaman Fasilitas.

## ✨ Fitur Utama

### 1. **Kelola Tag di Admin**
- Admin dapat menambah, edit, dan hapus tag galeri
- Setiap tag memiliki:
  - **Nama**: Nama tag yang ditampilkan (contoh: "Lab Komputer")
  - **Slug**: URL-friendly version (auto-generate, contoh: "lab-komputer")
  - **Urutan**: Untuk mengatur urutan tampilan tag

### 2. **Filter Dinamis di Halaman Fasilitas**
- Tag yang dibuat admin otomatis muncul sebagai tombol filter
- User dapat klik tag untuk filter foto berdasarkan kategori
- Tombol "Semua" untuk menampilkan semua foto

### 3. **Upload Foto dengan Tag**
- Saat upload foto di admin, bisa pilih tag dari dropdown
- Tag yang tersedia adalah tag yang sudah dibuat admin

## 🎯 Cara Menggunakan

### Untuk Admin:

1. **Login ke Dashboard Admin**
   - Buka `/login` dan login sebagai admin

2. **Buka Halaman Galeri Sekolah**
   - Dari dashboard, klik menu "Galeri Sekolah"

3. **Kelola Tag**
   - Klik tombol "🏷️ Kelola Tag" di kanan atas
   - Modal akan terbuka menampilkan:
     - Form untuk tambah/edit tag
     - Daftar tag yang sudah ada

4. **Tambah Tag Baru**
   - Isi nama tag (contoh: "Lab Bahasa")
   - Isi urutan (angka untuk sorting)
   - Klik "Tambah"
   - Tag akan otomatis muncul di filter

5. **Edit Tag**
   - Klik tombol "Edit" pada tag yang ingin diubah
   - Form akan terisi dengan data tag
   - Ubah nama/urutan, lalu klik "Update"

6. **Hapus Tag**
   - Klik tombol "Hapus" pada tag yang ingin dihapus
   - Konfirmasi penghapusan
   - **Catatan**: Foto dengan tag ini tidak akan terhapus

7. **Upload Foto dengan Tag**
   - Klik tombol "+ Upload Foto"
   - Pilih foto
   - Isi judul foto
   - Pilih kategori/tag dari dropdown
   - Klik "Upload"

### Untuk User (Pengunjung):

1. **Buka Halaman Fasilitas**
   - Klik menu "Fasilitas" di navbar

2. **Filter Foto**
   - Klik tombol tag untuk filter foto
   - Klik "Semua" untuk melihat semua foto

## 🗄️ Database

### Tabel: `tag_galeri`
```sql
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
```

### Tag Default:
1. Lab
2. Ruang Komputer
3. UKS
4. Perpustakaan
5. Mushola
6. Kantin
7. Ruang Kelas

## 🔌 API Endpoints

### 1. Get All Tags
```
GET /api/konten/tag-galeri
Response: {
  "data": [
    {
      "id": 1,
      "nama": "Lab",
      "slug": "lab",
      "urutan": 1
    }
  ]
}
```

### 2. Create Tag
```
POST /api/konten/tag-galeri
Content-Type: multipart/form-data
Body:
  - nama: string (required)
  - urutan: int (default: 0)

Response: {
  "message": "Tag berhasil ditambahkan",
  "data": { "id": 1, "nama": "Lab", "slug": "lab" }
}
```

### 3. Update Tag
```
PUT /api/konten/tag-galeri/{tag_id}
Content-Type: multipart/form-data
Body:
  - nama: string (required)
  - urutan: int (default: 0)

Response: {
  "message": "Tag berhasil diupdate",
  "data": { "id": 1, "nama": "Lab Baru", "slug": "lab-baru" }
}
```

### 4. Delete Tag
```
DELETE /api/konten/tag-galeri/{tag_id}
Response: {
  "message": "Tag berhasil dihapus"
}
```

## 📁 File yang Dimodifikasi

### Backend:
1. `app/db/models/konten_model.py` - Tambah model `TagGaleri`
2. `app/modules/konten/routes.py` - Tambah endpoint CRUD tag galeri
3. `create_tag_galeri_table.py` - Script untuk membuat tabel dan data default

### Frontend:
1. `frontend/src/services/api.js` - Tambah API service untuk tag galeri
2. `frontend/src/pages/KelolaGaleri.jsx` - Tambah UI kelola tag
3. `frontend/src/pages/Fasilitas.jsx` - Update filter menggunakan tag dinamis

## 🚀 Setup

Jika belum membuat tabel, jalankan:
```bash
python create_tag_galeri_table.py
```

## 💡 Tips

1. **Nama Tag yang Baik**:
   - Singkat dan jelas (contoh: "Lab", bukan "Laboratorium Komputer dan Multimedia")
   - Konsisten dengan kategori yang ada
   - Mudah dipahami user

2. **Urutan Tag**:
   - Gunakan kelipatan 10 (10, 20, 30) untuk memudahkan insert tag baru di tengah
   - Tag dengan urutan lebih kecil muncul lebih dulu

3. **Slug Auto-Generate**:
   - Slug dibuat otomatis dari nama tag
   - Spasi dan karakter khusus diganti dengan dash (-)
   - Contoh: "Lab Komputer" → "lab-komputer"

## ⚠️ Catatan Penting

1. **Hapus Tag**: Menghapus tag tidak akan menghapus foto yang menggunakan tag tersebut
2. **Duplikat**: Sistem mencegah pembuatan tag dengan nama yang sama (berdasarkan slug)
3. **Tag "Umum"**: Tag default yang selalu ada untuk foto tanpa kategori spesifik
