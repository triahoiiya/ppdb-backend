# 🧪 Cara Test Galeri Fasilitas

## Langkah-langkah Testing

### 1️⃣ Persiapan Data

#### A. Pastikan Tag Sudah Ada
```bash
# Jalankan script untuk membuat tag default (jika belum)
python create_tag_galeri_table.py
```

Tag default yang akan dibuat:
- Lab
- Ruang Komputer
- UKS
- Perpustakaan
- Mushola
- Kantin
- Ruang Kelas

#### B. Cek Tag di Database
```sql
SELECT * FROM tag_galeri WHERE is_active = 1;
```

Expected output:
```
id | nama           | slug           | urutan | is_active
---|----------------|----------------|--------|----------
1  | Lab            | lab            | 1      | 1
2  | Ruang Komputer | ruang-komputer | 2      | 1
3  | UKS            | uks            | 3      | 1
...
```

---

### 2️⃣ Upload Foto di Admin

#### A. Login ke Admin
1. Buka browser: `http://localhost:5173/login`
2. Login dengan akun admin
3. Klik menu "Galeri Sekolah"

#### B. Upload Beberapa Foto
Upload minimal 3 foto dengan kategori berbeda:

**Foto 1:**
- Judul: "Lab Komputer Baru"
- Kategori: **Lab**
- Deskripsi: "Fasilitas lab komputer dengan 30 unit PC"
- Upload foto lab

**Foto 2:**
- Judul: "Perpustakaan Sekolah"
- Kategori: **Perpustakaan**
- Deskripsi: "Perpustakaan dengan koleksi 5000+ buku"
- Upload foto perpustakaan

**Foto 3:**
- Judul: "Ruang Kelas 7A"
- Kategori: **Ruang Kelas**
- Deskripsi: "Ruang kelas ber-AC dengan proyektor"
- Upload foto ruang kelas

**Foto 4:**
- Judul: "Kantin Sekolah"
- Kategori: **Kantin**
- Deskripsi: "Kantin bersih dan nyaman"
- Upload foto kantin

#### C. Verifikasi Upload Berhasil
- Cek di halaman admin: semua foto muncul
- Cek di database:
```sql
SELECT id, judul, kategori FROM galeri_sekolah WHERE is_active = 1;
```

Expected output:
```
id | judul                  | kategori
---|------------------------|-------------
1  | Lab Komputer Baru      | lab
2  | Perpustakaan Sekolah   | perpustakaan
3  | Ruang Kelas 7A         | ruang-kelas
4  | Kantin Sekolah         | kantin
```

---

### 3️⃣ Test Halaman Fasilitas

#### A. Buka Halaman Fasilitas
1. Buka browser: `http://localhost:5173/fasilitas`
2. Tunggu halaman load

#### B. Test Tombol "Semua"
**Expected Result:**
- ✅ Semua foto muncul (4 foto)
- ✅ Tidak ada filter aktif
- ✅ Tombol "Semua" berwarna biru (active)

**Cara Test:**
1. Refresh halaman
2. Pastikan semua foto muncul
3. Klik tombol "Semua"
4. Pastikan tetap menampilkan semua foto

#### C. Test Filter "Lab"
**Expected Result:**
- ✅ Hanya foto dengan kategori "lab" yang muncul (1 foto)
- ✅ Tombol "Lab" berwarna biru (active)
- ✅ Foto lain tidak muncul

**Cara Test:**
1. Klik tombol "Lab"
2. Pastikan hanya foto "Lab Komputer Baru" yang muncul
3. Cek badge kategori di foto: harus tertulis "lab"

#### D. Test Filter "Perpustakaan"
**Expected Result:**
- ✅ Hanya foto dengan kategori "perpustakaan" yang muncul (1 foto)
- ✅ Tombol "Perpustakaan" berwarna biru (active)

**Cara Test:**
1. Klik tombol "Perpustakaan"
2. Pastikan hanya foto "Perpustakaan Sekolah" yang muncul

#### E. Test Filter "Ruang Kelas"
**Expected Result:**
- ✅ Hanya foto dengan kategori "ruang-kelas" yang muncul (1 foto)
- ✅ Tombol "Ruang Kelas" berwarna biru (active)

**Cara Test:**
1. Klik tombol "Ruang Kelas"
2. Pastikan hanya foto "Ruang Kelas 7A" yang muncul

#### F. Test Filter "Kantin"
**Expected Result:**
- ✅ Hanya foto dengan kategori "kantin" yang muncul (1 foto)
- ✅ Tombol "Kantin" berwarna biru (active)

**Cara Test:**
1. Klik tombol "Kantin"
2. Pastikan hanya foto "Kantin Sekolah" yang muncul

#### G. Test Kembali ke "Semua"
**Expected Result:**
- ✅ Semua foto muncul kembali (4 foto)

**Cara Test:**
1. Klik tombol "Semua"
2. Pastikan semua foto muncul kembali

---

### 4️⃣ Test Browser Console

#### A. Buka Developer Tools
1. Tekan `F12` atau `Ctrl+Shift+I`
2. Buka tab "Console"

#### B. Cek Error
**Expected Result:**
- ✅ Tidak ada error merah
- ✅ Tidak ada warning kuning (kecuali warning biasa dari React)

#### C. Cek Network Request
1. Buka tab "Network"
2. Refresh halaman
3. Cari request: `galeri`

**Expected Result:**
- ✅ Status: 200 OK
- ✅ Response berisi array foto
- ✅ Tidak ada parameter `kategori` di URL (fetch semua)

Example URL:
```
http://localhost:8000/api/konten/galeri
```

NOT:
```
http://localhost:8000/api/konten/galeri?kategori=fasilitas  ❌
```

---

### 5️⃣ Test Edge Cases

#### A. Test Tanpa Foto
1. Hapus semua foto di admin
2. Buka halaman Fasilitas
3. **Expected:** Muncul pesan "Belum ada foto fasilitas."

#### B. Test Foto dengan Kategori "Umum"
1. Upload foto dengan kategori "Umum"
2. Buka halaman Fasilitas
3. Klik "Semua" → foto muncul ✅
4. Klik tag lain → foto tidak muncul ✅

#### C. Test Tag Tanpa Foto
1. Klik tombol "UKS" (belum ada foto)
2. **Expected:** Muncul pesan "Belum ada foto fasilitas."

---

## 📋 Checklist Testing

### ✅ Persiapan
- [ ] Tag sudah ada di database
- [ ] Minimal 4 foto sudah diupload dengan kategori berbeda

### ✅ Halaman Fasilitas
- [ ] Semua foto muncul saat pertama kali load
- [ ] Tombol "Semua" menampilkan semua foto
- [ ] Filter "Lab" hanya menampilkan foto lab
- [ ] Filter "Perpustakaan" hanya menampilkan foto perpustakaan
- [ ] Filter "Ruang Kelas" hanya menampilkan foto ruang kelas
- [ ] Filter "Kantin" hanya menampilkan foto kantin
- [ ] Kembali ke "Semua" menampilkan semua foto

### ✅ Browser Console
- [ ] Tidak ada error merah
- [ ] Network request berhasil (200 OK)
- [ ] Response berisi data foto

### ✅ Edge Cases
- [ ] Tanpa foto: muncul pesan "Belum ada foto"
- [ ] Foto dengan kategori "Umum" hanya muncul di "Semua"
- [ ] Tag tanpa foto: muncul pesan "Belum ada foto"

---

## 🐛 Troubleshooting

### Problem: Foto tidak muncul sama sekali
**Solusi:**
1. Cek console browser (F12) untuk error
2. Cek network tab: pastikan API response berisi data
3. Cek database: `SELECT * FROM galeri_sekolah WHERE is_active = 1;`
4. Pastikan backend running: `http://localhost:8000/docs`

### Problem: Filter tidak bekerja
**Solusi:**
1. Cek kategori di database: harus berupa slug (lowercase, dash-separated)
2. Cek slug di tag_galeri: harus sama dengan kategori di galeri_sekolah
3. Cek console: tambahkan `console.log(activeTab, filtered)` di Fasilitas.jsx

### Problem: Tombol "Semua" tidak menampilkan semua
**Solusi:**
1. Cek logic di Fasilitas.jsx: `activeTab ? galeri.filter(...) : galeri`
2. Pastikan `activeTab` di-set ke empty string `''` saat klik "Semua"
3. Cek console: `console.log('activeTab:', activeTab)`

---

## 🎯 Expected Final Result

### Halaman Fasilitas
```
┌─────────────────────────────────────────────────────┐
│                    FASILITAS                        │
│  Fasilitas lengkap dan modern untuk mendukung...   │
└─────────────────────────────────────────────────────┘

[Semua] [Lab] [Ruang Komputer] [UKS] [Perpustakaan] ...

┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ Lab Komputer │ │ Perpustakaan │ │ Ruang Kelas  │
│    Baru      │ │   Sekolah    │ │     7A       │
│              │ │              │ │              │
│   [lab]      │ │[perpustakaan]│ │[ruang-kelas] │
└──────────────┘ └──────────────┘ └──────────────┘

┌──────────────┐
│    Kantin    │
│   Sekolah    │
│              │
│  [kantin]    │
└──────────────┘
```

### Saat Klik "Lab"
```
[Semua] [Lab*] [Ruang Komputer] [UKS] [Perpustakaan] ...

┌──────────────┐
│ Lab Komputer │
│    Baru      │
│              │
│   [lab]      │
└──────────────┘
```

### Saat Klik "Semua"
```
[Semua*] [Lab] [Ruang Komputer] [UKS] [Perpustakaan] ...

┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ Lab Komputer │ │ Perpustakaan │ │ Ruang Kelas  │ │    Kantin    │
│    Baru      │ │   Sekolah    │ │     7A       │ │   Sekolah    │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘
```

---

**Status:** ✅ READY TO TEST
**Date:** 2026-05-25
