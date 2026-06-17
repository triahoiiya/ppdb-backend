# 🧪 Testing Guide - Fitur Tag Galeri

## ✅ Checklist Testing

### 1. Setup Database ✅
```bash
python create_tag_galeri_table.py
```
**Expected Output:**
```
✓ Tabel tag_galeri berhasil dibuat
✓ Semua tag default berhasil ditambahkan
📋 Tag yang tersedia:
  1. Lab (lab) - urutan: 1
  2. Ruang Komputer (ruang-komputer) - urutan: 2
  ...
```

### 2. Test API Endpoint

#### A. Get All Tags
```bash
curl http://localhost:8000/api/konten/tag-galeri
```
**Expected Response:**
```json
{
  "data": [
    {"id": 1, "nama": "Lab", "slug": "lab", "urutan": 1},
    {"id": 2, "nama": "Ruang Komputer", "slug": "ruang-komputer", "urutan": 2},
    ...
  ]
}
```

#### B. Create Tag (via Postman/Thunder Client)
```
POST http://localhost:8000/api/konten/tag-galeri
Content-Type: multipart/form-data
Authorization: Bearer {your_token}

Body:
  nama: "Lapangan Olahraga"
  urutan: 8
```
**Expected Response:**
```json
{
  "message": "Tag berhasil ditambahkan",
  "data": {
    "id": 8,
    "nama": "Lapangan Olahraga",
    "slug": "lapangan-olahraga"
  }
}
```

### 3. Test Frontend - Admin

#### Step 1: Login
1. Buka browser: `http://localhost:5173/login`
2. Login dengan akun admin
3. Redirect ke dashboard

#### Step 2: Buka Galeri Sekolah
1. Dari dashboard, klik "Galeri Sekolah"
2. Halaman galeri terbuka
3. **Verifikasi**: Ada tombol "🏷️ Kelola Tag" di kanan atas

#### Step 3: Kelola Tag
1. Klik tombol "🏷️ Kelola Tag"
2. Modal terbuka
3. **Verifikasi**: 
   - Form tambah tag terlihat
   - Daftar 7 tag default terlihat

#### Step 4: Tambah Tag Baru
1. Isi form:
   - Nama: "Aula"
   - Urutan: 8
2. Klik "Tambah"
3. **Verifikasi**:
   - Alert/notifikasi sukses
   - Tag "Aula" muncul di daftar
   - Tag "Aula" muncul di filter di atas galeri

#### Step 5: Edit Tag
1. Klik tombol "Edit" pada tag "Aula"
2. Form terisi dengan data tag
3. Ubah nama menjadi "Aula Serbaguna"
4. Klik "Update"
5. **Verifikasi**:
   - Tag berubah menjadi "Aula Serbaguna"
   - Slug berubah menjadi "aula-serbaguna"

#### Step 6: Upload Foto dengan Tag Baru
1. Tutup modal kelola tag
2. Klik "+ Upload Foto"
3. Pilih foto
4. Isi judul: "Aula Sekolah"
5. Pilih kategori: "Aula Serbaguna"
6. Klik "Upload"
7. **Verifikasi**:
   - Foto berhasil diupload
   - Foto muncul di galeri
   - Badge kategori "aula-serbaguna" terlihat

#### Step 7: Filter dengan Tag Baru
1. Klik tombol filter "Aula Serbaguna"
2. **Verifikasi**:
   - Hanya foto dengan kategori "aula-serbaguna" yang muncul
   - Tombol "Aula Serbaguna" aktif (bg-slate-700)

#### Step 8: Hapus Tag
1. Buka modal "Kelola Tag" lagi
2. Klik "Hapus" pada tag "Aula Serbaguna"
3. Konfirmasi hapus
4. **Verifikasi**:
   - Tag hilang dari daftar
   - Tag hilang dari filter
   - Foto dengan tag tersebut masih ada (tidak terhapus)

### 4. Test Frontend - Public (Halaman Fasilitas)

#### Step 1: Buka Halaman Fasilitas
1. Logout dari admin (atau buka incognito)
2. Buka: `http://localhost:5173/fasilitas`
3. **Verifikasi**:
   - Halaman Fasilitas terbuka
   - Filter tag terlihat di bawah header

#### Step 2: Test Filter
1. Klik tombol "Semua"
2. **Verifikasi**: Semua foto muncul
3. Klik tombol "Lab"
4. **Verifikasi**: Hanya foto dengan kategori "lab" yang muncul
5. Klik tombol "UKS"
6. **Verifikasi**: Hanya foto dengan kategori "uks" yang muncul

#### Step 3: Verifikasi Tag Dinamis
1. Buka 2 tab browser
2. Tab 1: Halaman Fasilitas (public)
3. Tab 2: Admin - Kelola Tag
4. Di tab 2, tambah tag baru "Masjid"
5. Refresh tab 1
6. **Verifikasi**: Tag "Masjid" muncul di filter

## 🐛 Common Issues & Solutions

### Issue 1: API Error 401 Unauthorized
**Solusi**: 
- Pastikan sudah login
- Token ada di localStorage
- Token belum expired

### Issue 2: Tag tidak muncul di filter
**Solusi**:
- Refresh halaman
- Cek console browser untuk error
- Cek API response di Network tab

### Issue 3: Slug duplikat error
**Solusi**:
- Gunakan nama tag yang berbeda
- Contoh: "Lab" sudah ada, gunakan "Lab Bahasa"

### Issue 4: Foto tidak ter-filter
**Solusi**:
- Pastikan kategori foto sesuai dengan slug tag
- Contoh: Tag "Lab" → slug "lab" → foto kategori harus "lab"

## 📊 Test Results Template

```
✅ Setup Database: PASS
✅ API Get Tags: PASS
✅ API Create Tag: PASS
✅ API Update Tag: PASS
✅ API Delete Tag: PASS
✅ Admin - Kelola Tag Modal: PASS
✅ Admin - Tambah Tag: PASS
✅ Admin - Edit Tag: PASS
✅ Admin - Hapus Tag: PASS
✅ Admin - Upload Foto dengan Tag: PASS
✅ Public - Filter Tag: PASS
✅ Public - Tag Dinamis: PASS

Total: 12/12 PASSED
```

## 🎯 Performance Testing

### Load Test:
1. Tambah 50 tag
2. Upload 100 foto
3. Test filter performance
4. **Expected**: Filter tetap smooth, tidak lag

### Stress Test:
1. Buka 10 tab browser
2. Semua tab buka halaman Fasilitas
3. Klik filter secara bersamaan
4. **Expected**: Tidak ada crash, data konsisten

## 📝 Notes

- Semua test harus PASS sebelum deploy ke production
- Jika ada test yang FAIL, cek error di console
- Dokumentasikan error yang ditemukan
- Fix error sebelum lanjut testing berikutnya

## ✨ Happy Testing! 🚀
