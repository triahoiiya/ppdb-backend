# Fitur Cek Hasil Seleksi

## Deskripsi

Fitur ini memungkinkan calon siswa untuk mengecek hasil seleksi PPDB secara mandiri menggunakan NIK dan tanggal lahir mereka, tanpa perlu login.

---

## 🎯 Cara Menggunakan

### Untuk Calon Siswa

1. **Buka halaman Beranda**
   ```
   http://localhost:5173/
   ```

2. **Klik tombol "Cek Hasil Seleksi"**
   - Atau langsung ke: http://localhost:5173/cek-hasil

3. **Masukkan Data**
   - NIK (16 digit)
   - Tanggal Lahir (format: DD/MM/YYYY)

4. **Klik "Cek Hasil Seleksi"**

5. **Lihat Hasil**
   - ✅ **DITERIMA** - Selamat! Anda diterima
   - ❌ **DITOLAK** - Mohon maaf, belum dapat diterima
   - ⏳ **MENUNGGU** - Masih dalam proses verifikasi

---

## 📊 Informasi yang Ditampilkan

### Status Diterima
- Status: DITERIMA (hijau)
- Pesan: "Selamat! Anda diterima sebagai siswa baru..."
- Detail lengkap pendaftaran
- Informasi daftar ulang

### Status Ditolak
- Status: DITOLAK (merah)
- Pesan: "Mohon maaf, Anda belum dapat diterima..."
- Alasan penolakan (usia/kuota)
- Detail lengkap pendaftaran

### Status Menunggu
- Status: MENUNGGU (kuning)
- Pesan: "Pendaftaran sedang dalam proses verifikasi..."
- Detail lengkap pendaftaran

### Detail yang Ditampilkan
- Nomor Pendaftaran
- Nama Lengkap
- NIK
- Jenis Kelamin
- Tempat, Tanggal Lahir
- Usia (per 1 Juli)
- Tahun Ajaran
- Tanggal Pendaftaran
- Tanggal Verifikasi (jika sudah)
- Catatan (jika ada)

---

## 🔧 Implementasi Teknis

### Backend

#### Endpoint API
```
POST /api/v2/siswa/cek-hasil
```

#### Request Body
```json
{
  "nik": "3201234567890123",
  "tanggal_lahir": "2017-08-15",
  "tahun_ajaran": "2024/2025"
}
```

#### Response (Diterima)
```json
{
  "status_penerimaan": "diterima",
  "status_label": "DITERIMA",
  "status_class": "success",
  "pesan": "Selamat! Anda diterima sebagai siswa baru tahun ajaran 2024/2025.",
  "data": {
    "nomor_pendaftaran": "PPDB202420250001",
    "nama_lengkap": "Ahmad Rizki",
    "nik": "3201234567890123",
    "jenis_kelamin": "Laki-laki",
    "tempat_lahir": "Jakarta",
    "tanggal_lahir": "2017-08-15",
    "usia": 6.88,
    "tahun_ajaran": "2024/2025",
    "tanggal_daftar": "2024-01-15",
    "tanggal_verifikasi": "2024-02-01",
    "catatan": "Diterima - Usia: 6.88 tahun pada 1 Juli"
  }
}
```

#### Response (Ditolak)
```json
{
  "status_penerimaan": "ditolak",
  "status_label": "DITOLAK",
  "status_class": "danger",
  "pesan": "Mohon maaf, Anda belum dapat diterima pada tahun ajaran ini.",
  "data": {
    "nomor_pendaftaran": "PPDB202420250065",
    "nama_lengkap": "Budi Santoso",
    "nik": "3201234567890124",
    "jenis_kelamin": "Laki-laki",
    "tempat_lahir": "Bandung",
    "tanggal_lahir": "2018-09-10",
    "usia": 5.81,
    "tahun_ajaran": "2024/2025",
    "tanggal_daftar": "2024-01-20",
    "tanggal_verifikasi": null,
    "catatan": "Usia kurang dari 6 tahun (usia: 5.81 tahun)"
  }
}
```

#### Response (Error - Data Tidak Ditemukan)
```json
{
  "detail": "Data tidak ditemukan. Pastikan NIK dan tanggal lahir sudah benar."
}
```

### Frontend

#### Route
```
/cek-hasil
```

#### File
- `frontend/src/pages/CekHasil.jsx` - Komponen halaman
- `frontend/src/styles/cek-hasil.css` - Styling

#### Fitur
- Form input NIK dan tanggal lahir
- Validasi input (NIK 16 digit, tanggal lahir required)
- Loading state saat proses
- Error handling
- Display hasil dengan warna sesuai status
- Responsive design

---

## 🔒 Keamanan

### Validasi Backend
- NIK harus 16 digit
- Tanggal lahir harus valid
- NIK dan tanggal lahir harus cocok (double verification)
- Tidak menampilkan data sensitif lainnya

### Validasi Frontend
- Input NIK hanya angka
- Maxlength 16 digit
- Tanggal lahir menggunakan date picker
- Error message yang jelas

### Privacy
- Tidak perlu login
- Hanya menampilkan data pendaftaran sendiri
- Tidak bisa melihat data orang lain tanpa NIK dan tanggal lahir

---

## 🎨 UI/UX

### Design
- Gradient background (purple)
- Card-based layout
- Clean dan modern
- Status badge dengan icon
- Color coding:
  - Hijau: Diterima
  - Merah: Ditolak
  - Kuning: Menunggu

### Responsive
- Mobile-friendly
- Tablet-friendly
- Desktop-optimized

### Accessibility
- Label yang jelas
- Error message yang informatif
- Keyboard navigation
- Screen reader friendly

---

## 📝 Testing

### Test Manual

1. **Test dengan data yang ada**
   ```bash
   # Buat data test
   python test_seleksi_otomatis.py create-test
   
   # Jalankan seleksi
   python test_seleksi_otomatis.py
   ```

2. **Cek hasil di frontend**
   - Buka http://localhost:5173/cek-hasil
   - Masukkan NIK dan tanggal lahir dari data test
   - Verifikasi hasil sesuai status

### Test API

```bash
# Test dengan cURL
curl -X POST "http://localhost:8000/api/v2/siswa/cek-hasil" \
  -H "Content-Type: application/json" \
  -d '{
    "nik": "3300000000000001",
    "tanggal_lahir": "2017-08-15",
    "tahun_ajaran": "2024/2025"
  }'
```

### Test Cases

| Test Case | NIK | Tanggal Lahir | Expected Result |
|-----------|-----|---------------|-----------------|
| Data valid - Diterima | Valid NIK | Valid Date | Status: DITERIMA |
| Data valid - Ditolak | Valid NIK | Valid Date | Status: DITOLAK |
| Data valid - Pending | Valid NIK | Valid Date | Status: MENUNGGU |
| NIK salah | Invalid NIK | Valid Date | Error: Data tidak ditemukan |
| Tanggal lahir salah | Valid NIK | Invalid Date | Error: Data tidak ditemukan |
| NIK kurang dari 16 digit | Short NIK | Valid Date | Error: NIK harus 16 digit |
| Field kosong | Empty | Empty | Error: Harus diisi |

---

## 🚀 Deployment

### Checklist
- [x] Backend endpoint ready
- [x] Frontend page ready
- [x] Styling complete
- [x] Route configured
- [x] Link from homepage
- [x] Error handling
- [x] Responsive design
- [x] Documentation

### Production Notes
1. Pastikan database sudah ada data pendaftaran
2. Pastikan seleksi sudah dijalankan (ada status verified/rejected)
3. Test dengan data real sebelum go-live
4. Monitor error logs
5. Siapkan FAQ untuk user

---

## 📞 Support

### FAQ

**Q: Data tidak ditemukan, kenapa?**
A: Pastikan NIK dan tanggal lahir yang dimasukkan sesuai dengan data saat pendaftaran.

**Q: Status masih "Menunggu", kapan akan diupdate?**
A: Status akan diupdate setelah proses seleksi selesai. Silakan cek kembali secara berkala.

**Q: Saya diterima, apa langkah selanjutnya?**
A: Silakan datang ke sekolah untuk melakukan daftar ulang dengan membawa dokumen yang diperlukan.

**Q: Saya ditolak, apakah bisa daftar lagi?**
A: Silakan hubungi pihak sekolah untuk informasi lebih lanjut mengenai pendaftaran tahun ajaran berikutnya.

---

## 📄 File yang Dibuat

### Backend
1. `app/modules/siswa/routes_v2.py` - Endpoint `/cek-hasil`
2. `app/modules/siswa/service_v2.py` - Function `cek_hasil_seleksi()`
3. `app/modules/siswa/schema.py` - Schema `CekHasilRequest`

### Frontend
1. `frontend/src/pages/CekHasil.jsx` - Halaman cek hasil
2. `frontend/src/styles/cek-hasil.css` - Styling
3. `frontend/src/App.jsx` - Route configuration
4. `frontend/src/pages/Beranda.jsx` - Link ke cek hasil

### Documentation
1. `FITUR_CEK_HASIL.md` - Dokumentasi lengkap (file ini)

---

**Status:** ✅ SELESAI & SIAP DIGUNAKAN

**URL:** http://localhost:5173/cek-hasil
