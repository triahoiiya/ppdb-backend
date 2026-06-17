# 🎓 Sistem Seleksi Otomatis PPDB

## Quick Start

### 1️⃣ Via Dashboard (Paling Mudah)
```
1. Buka: http://localhost:5173/login
2. Login sebagai admin
3. Klik tombol "Seleksi Otomatis"
4. Konfirmasi → Selesai!
```

### 2️⃣ Via API
```bash
curl -X POST "http://localhost:8000/api/v2/siswa/seleksi/otomatis?tahun_ajaran=2024/2025&kuota=60"
```

### 3️⃣ Via Script Testing
```bash
# Buat data test
python test_seleksi_otomatis.py create-test

# Jalankan seleksi
python test_seleksi_otomatis.py
```

---

## 📋 Kriteria Seleksi

| Kriteria | Nilai |
|----------|-------|
| Minimal Usia | 6 tahun (pada 1 Juli) |
| Prioritas | Usia 7 tahun atau lebih |
| Kuota | 60 siswa (default) |
| Tanggal Referensi | 1 Juli tahun ajaran |

---

## 📊 Hasil Seleksi

### ✅ DITERIMA (verified)
- Usia ≥ 6 tahun
- Masuk 60 teratas
- Catatan: "Diterima - Usia: X.XX tahun pada 1 Juli"

### ❌ DITOLAK (rejected)

**Alasan 1: Usia**
- Usia < 6 tahun
- Catatan: "Usia kurang dari 6 tahun (usia: X.XX tahun)"

**Alasan 2: Kuota**
- Usia ≥ 6 tahun tapi tidak masuk 60 teratas
- Catatan: "Ditolak - Kuota penuh (usia: X.XX tahun)"

---

## 📁 Dokumentasi Lengkap

| File | Deskripsi |
|------|-----------|
| `SISTEM_SELEKSI.md` | Dokumentasi teknis lengkap |
| `CARA_MENGGUNAKAN_SELEKSI.md` | Panduan user-friendly |
| `API_SELEKSI.md` | Dokumentasi API endpoint |
| `IMPLEMENTASI_SELEKSI_LENGKAP.md` | Ringkasan implementasi |

---

## 🔧 File yang Dimodifikasi

### Backend
- ✅ `app/modules/siswa/service_v2.py` - Fungsi seleksi
- ✅ `app/modules/siswa/routes_v2.py` - API endpoint

### Frontend
- ✅ `frontend/src/pages/Dashboard.jsx` - UI & handler
- ✅ `frontend/src/styles/dashboard.css` - Styling tombol

### Testing
- ✅ `test_seleksi_otomatis.py` - Script testing

---

## ⚠️ Penting!

1. **Backup database** sebelum menjalankan seleksi
2. Proses ini **tidak bisa di-undo**
3. Hanya pendaftaran **status pending** yang diproses
4. Pastikan **tanggal lahir** siswa sudah benar

---

## 💡 Contoh Perhitungan

```
Siswa A
├─ Tanggal Lahir: 15 Agustus 2017
├─ Referensi: 1 Juli 2024
├─ Usia: 6.88 tahun
└─ Status: ✅ DITERIMA

Siswa B
├─ Tanggal Lahir: 10 September 2018
├─ Referensi: 1 Juli 2024
├─ Usia: 5.81 tahun
└─ Status: ❌ DITOLAK (usia < 6)

Siswa C
├─ Tanggal Lahir: 20 Juni 2017
├─ Referensi: 1 Juli 2024
├─ Usia: 7.03 tahun
└─ Status: ✅ DITERIMA (prioritas tinggi)
```

---

## 🎯 Status

**✅ SELESAI & SIAP DIGUNAKAN**

Semua fitur telah diimplementasikan dan ditest.

---

**Butuh bantuan?** Baca dokumentasi lengkap di file-file di atas.
