# Fix: Galeri Tidak Muncul di Halaman Fasilitas

## 🐛 Problem
1. **Gambar yang diupload di Galeri Sekolah tidak muncul di halaman Fasilitas**
2. **Tombol "Semua" tidak menampilkan semua foto**

## 🔍 Root Cause
1. **Fetch dengan filter yang salah**: 
   - Halaman Fasilitas fetch dengan parameter `'fasilitas'` yang tidak ada di database
   - Seharusnya fetch SEMUA foto tanpa filter
   
2. **Filter logic yang salah**:
   - Menggunakan `.includes()` yang tidak exact match
   - Seharusnya menggunakan exact match `===`

## ✅ Solution Implemented

### File: `frontend/src/pages/Fasilitas.jsx`

#### 1. Fetch Semua Galeri (Tanpa Filter)
```javascript
// ❌ SEBELUM (salah)
kontenAPI.getGaleri('fasilitas')

// ✅ SESUDAH (benar)
kontenAPI.getGaleri()  // Fetch SEMUA foto
```

#### 2. Filter Logic dengan Exact Match
```javascript
// ❌ SEBELUM (salah)
const filtered = activeTab
  ? galeri.filter(g => g.kategori.includes(activeTab))
  : galeri;

// ✅ SESUDAH (benar)
const filtered = activeTab
  ? galeri.filter(g => g.kategori === activeTab)  // Exact match dengan slug
  : galeri;  // Tampilkan semua jika activeTab kosong
```

#### 3. Tombol "Semua" Menampilkan Semua Foto
```javascript
<button
  onClick={() => setActiveTab('')}  // Set ke empty string
  className={...}
>
  Semua
</button>
```

## 🎯 How It Works Now

### 1. **Saat Halaman Load**
- Fetch SEMUA foto dari database (tidak ada filter)
- Fetch semua tag dari database
- Default: tampilkan semua foto (activeTab = '')

### 2. **Saat Klik Tombol "Semua"**
- Set `activeTab = ''` (empty string)
- Filter: `activeTab ? galeri.filter(...) : galeri`
- Karena `activeTab` kosong, tampilkan semua foto

### 3. **Saat Klik Tag Tertentu (misal: "Lab")**
- Set `activeTab = 'lab'` (slug dari tag)
- Filter: `galeri.filter(g => g.kategori === 'lab')`
- Hanya tampilkan foto dengan kategori = 'lab'

## 📊 Data Flow

```
1. Admin Upload Foto di Galeri Sekolah
   ├─ Judul: "Lab Komputer Baru"
   ├─ Kategori: "lab" (slug dari tag "Lab")
   └─ Simpan ke database: galeri_sekolah.kategori = "lab"

2. User Buka Halaman Fasilitas
   ├─ Fetch: GET /api/konten/galeri (tanpa filter)
   ├─ Response: [{ id: 1, judul: "Lab Komputer Baru", kategori: "lab", ... }]
   └─ Tampilkan semua foto

3. User Klik Tombol "Lab"
   ├─ Set activeTab = "lab"
   ├─ Filter: galeri.filter(g => g.kategori === "lab")
   └─ Tampilkan hanya foto dengan kategori "lab"

4. User Klik Tombol "Semua"
   ├─ Set activeTab = ""
   ├─ Filter: galeri (tidak ada filter)
   └─ Tampilkan semua foto
```

## 🧪 Testing Checklist

### Test 1: Upload Foto di Admin
- [ ] Login ke admin
- [ ] Buka "Galeri Sekolah"
- [ ] Upload foto dengan kategori "Lab"
- [ ] Upload foto dengan kategori "Ruang Kelas"
- [ ] Upload foto dengan kategori "Perpustakaan"

### Test 2: Cek Halaman Fasilitas
- [ ] Buka halaman Fasilitas (http://localhost:5173/fasilitas)
- [ ] Pastikan SEMUA foto muncul saat pertama kali load
- [ ] Klik tombol "Semua" → harus tampilkan semua foto
- [ ] Klik tombol "Lab" → hanya tampilkan foto dengan kategori "lab"
- [ ] Klik tombol "Ruang Kelas" → hanya tampilkan foto dengan kategori "ruang-kelas"
- [ ] Klik tombol "Perpustakaan" → hanya tampilkan foto dengan kategori "perpustakaan"

### Test 3: Verifikasi Data di Database
```sql
-- Cek data galeri
SELECT id, judul, kategori FROM galeri_sekolah WHERE is_active = 1;

-- Cek data tag
SELECT id, nama, slug FROM tag_galeri WHERE is_active = 1;
```

## 🔧 Troubleshooting

### Problem: Foto masih tidak muncul
**Solusi:**
1. Cek console browser (F12) untuk error
2. Cek network tab: pastikan API response berisi data
3. Cek database: pastikan `galeri_sekolah.is_active = 1`

### Problem: Filter tidak bekerja
**Solusi:**
1. Pastikan `galeri_sekolah.kategori` berisi slug yang valid (misal: "lab", "ruang-kelas")
2. Pastikan slug di database sama dengan slug di tag_galeri
3. Cek console: `console.log(activeTab, filtered)`

### Problem: Tombol "Semua" tidak menampilkan semua
**Solusi:**
1. Pastikan `activeTab` di-set ke empty string `''` (bukan `null` atau `undefined`)
2. Cek logic: `activeTab ? galeri.filter(...) : galeri`

## 📝 Notes

1. **Kategori di database harus berupa slug** (lowercase, dash-separated)
   - ✅ Benar: "lab", "ruang-kelas", "perpustakaan"
   - ❌ Salah: "Lab", "Ruang Kelas", "Perpustakaan"

2. **Tag di admin otomatis generate slug**
   - Input: "Lab Komputer" → Slug: "lab-komputer"
   - Input: "Ruang Kelas" → Slug: "ruang-kelas"

3. **Foto dengan kategori "umum" tetap muncul**
   - Saat klik "Semua": muncul
   - Saat klik tag tertentu: tidak muncul (kecuali ada tag "umum")

## ✨ Summary

**SEBELUM:**
- ❌ Fetch dengan filter 'fasilitas' yang tidak ada
- ❌ Filter logic pakai `.includes()` yang tidak exact
- ❌ Tombol "Semua" tidak menampilkan semua foto

**SESUDAH:**
- ✅ Fetch SEMUA foto tanpa filter
- ✅ Filter logic pakai exact match `===`
- ✅ Tombol "Semua" menampilkan semua foto
- ✅ Filter tag bekerja dengan benar

---

**Status:** ✅ FIXED
**Date:** 2026-05-25
**Files Modified:** `frontend/src/pages/Fasilitas.jsx`
