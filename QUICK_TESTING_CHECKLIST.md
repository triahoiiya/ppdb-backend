# ✅ Quick Testing Checklist - Sistem PPDB

## 🚀 Quick Start Testing (15 Menit)

### Setup
- [ ] Backend running di http://localhost:8000
- [ ] Frontend running di http://localhost:5173
- [ ] Database sudah di-setup
- [ ] Browser siap (Chrome/Firefox)

---

## 1️⃣ Smoke Test - Critical Path (5 Menit)

### Login Admin
- [ ] Buka http://localhost:5173/login
- [ ] Login dengan username: `admin`, password: `admin123`
- [ ] Berhasil masuk ke dashboard

### Upload Foto Galeri
- [ ] Klik menu "Galeri Sekolah"
- [ ] Klik "Upload Foto"
- [ ] Upload 1 foto dengan kategori "Lab"
- [ ] Foto berhasil muncul di galeri

### Cek Halaman Public
- [ ] Buka http://localhost:5173/fasilitas
- [ ] Foto yang diupload muncul
- [ ] Klik tombol "Lab" → foto muncul
- [ ] Klik tombol "Semua" → semua foto muncul

### Logout
- [ ] Klik tombol logout
- [ ] Berhasil logout, redirect ke login

**Status Smoke Test:** ☐ PASS ☐ FAIL

---

## 2️⃣ Functional Test - Core Features (10 Menit)

### Fitur Tag Galeri
- [ ] Login sebagai admin
- [ ] Buka "Galeri Sekolah" → Klik "Kelola Tag"
- [ ] Tambah tag baru: "Laboratorium IPA"
- [ ] Tag berhasil ditambahkan dengan slug "laboratorium-ipa"
- [ ] Edit tag → ubah nama jadi "Lab IPA"
- [ ] Tag berhasil diupdate
- [ ] Hapus tag → konfirmasi
- [ ] Tag berhasil dihapus

### Fitur Pendaftaran
- [ ] Logout dari admin
- [ ] Buka http://localhost:5173/pendaftaran
- [ ] Jika pendaftaran ditutup → muncul pesan "Pendaftaran Sedang Ditutup"
- [ ] Jika pendaftaran dibuka → formulir 4 step muncul
- [ ] Isi step 1 (Data Siswa) → Next
- [ ] Isi step 2 (Data Orang Tua) → Next
- [ ] Isi step 3 (Alamat) → Next
- [ ] Isi step 4 (Dokumen) → Submit
- [ ] Pendaftaran berhasil, muncul nomor pendaftaran

### Fitur Cek Hasil
- [ ] Buka http://localhost:5173/cek-hasil
- [ ] Input nomor pendaftaran yang valid
- [ ] Hasil muncul dengan status yang benar

**Status Functional Test:** ☐ PASS ☐ FAIL

---

## 3️⃣ UI/UX Quick Check (5 Menit)

### Responsiveness
- [ ] Buka halaman Beranda
- [ ] Resize browser ke mobile size (375px)
- [ ] Layout menyesuaikan dengan baik
- [ ] Navbar berubah jadi hamburger menu
- [ ] Resize ke tablet size (768px)
- [ ] Grid berubah jadi 2 kolom
- [ ] Resize ke desktop (1920px)
- [ ] Layout penuh dan rapi

### Navigation
- [ ] Klik menu "Beranda" → redirect ke beranda
- [ ] Klik menu "Profil" → redirect ke profil
- [ ] Klik menu "Fasilitas" → redirect ke fasilitas
- [ ] Klik menu "Ekstrakurikuler" → redirect ke ekstrakurikuler
- [ ] Klik menu "Pendaftaran" → redirect ke pendaftaran
- [ ] Klik menu "Cek Hasil" → redirect ke cek hasil

### Logo & Branding
- [ ] Logo Tut Wuri Handayani muncul di navbar
- [ ] Jika logo tidak ada → muncul placeholder emoji 🏛️

**Status UI/UX Test:** ☐ PASS ☐ FAIL

---

## 4️⃣ Error Handling Quick Check (3 Menit)

### Validation
- [ ] Buka form pendaftaran
- [ ] Submit tanpa isi field → muncul validasi
- [ ] Input email salah → muncul error format
- [ ] Input NIK kurang dari 16 digit → muncul error

### File Upload
- [ ] Upload file > 5MB → muncul error "File terlalu besar"
- [ ] Upload file .pdf di galeri → muncul error "Format tidak valid"

### Network Error
- [ ] Matikan backend
- [ ] Refresh halaman dashboard
- [ ] Muncul error message yang informatif

**Status Error Handling:** ☐ PASS ☐ FAIL

---

## 5️⃣ Security Quick Check (2 Menit)

### Authentication
- [ ] Logout dari admin
- [ ] Coba akses http://localhost:5173/dashboard tanpa login
- [ ] Redirect ke halaman login

### Authorization
- [ ] Login sebagai admin
- [ ] Coba akses API tanpa token (via Postman/curl)
- [ ] Return 401 Unauthorized

### Input Sanitization
- [ ] Input `<script>alert('XSS')</script>` di form
- [ ] Script tidak dieksekusi

**Status Security Test:** ☐ PASS ☐ FAIL

---

## 📊 Quick Test Summary

| Test Category | Status | Issues Found |
|---------------|--------|--------------|
| Smoke Test | ☐ Pass ☐ Fail | |
| Functional Test | ☐ Pass ☐ Fail | |
| UI/UX Test | ☐ Pass ☐ Fail | |
| Error Handling | ☐ Pass ☐ Fail | |
| Security Test | ☐ Pass ☐ Fail | |

**Overall Status:** ☐ PASS ☐ FAIL

---

## 🐛 Issues Found (Quick Notes)

```
1. [Issue 1]
   Severity: [High/Medium/Low]
   
2. [Issue 2]
   Severity: [High/Medium/Low]
   
3. [Issue 3]
   Severity: [High/Medium/Low]
```

---

## 📝 Notes

```
[Tulis catatan singkat di sini]
```

---

## ✅ Decision

☐ **PROCEED TO FULL TESTING** - Quick test passed, lanjut ke full black box testing  
☐ **FIX CRITICAL BUGS FIRST** - Ada critical bugs yang harus diperbaiki dulu  
☐ **NEED INVESTIGATION** - Ada issue yang perlu investigasi lebih lanjut  

---

**Tested by:** _____________________  
**Date:** _____________________  
**Time:** _____ - _____  
**Duration:** _____ minutes

---

## 🔄 Next Steps

Jika quick test PASS:
1. Lanjut ke full black box testing (BLACK_BOX_TESTING.md)
2. Dokumentasikan hasil di BLACK_BOX_TESTING_SUMMARY.md

Jika quick test FAIL:
1. Catat semua bugs yang ditemukan
2. Report ke development team
3. Tunggu bug fix
4. Ulangi quick test

---

**Document Version:** 1.0  
**Last Updated:** 25 Mei 2026
