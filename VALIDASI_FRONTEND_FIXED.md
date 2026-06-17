# Fix Validasi Frontend - Pendaftaran PPDB

## Masalah Sebelumnya

Sebelum fix, frontend **tidak melakukan validasi format data** sebelum user klik tombol "Lanjut". Akibatnya:

### Step 1 - Data Siswa:
❌ User bisa mengisi **NIK dengan huruf** (contoh: `vgd1ruiuolnklnlk`)  
❌ User bisa mengisi **Nama dengan angka** (contoh: `23445788909`)  
❌ User bisa mengisi **Tempat Lahir dengan angka** (contoh: `56574`)

### Step 2 - Data Alamat:
❌ User bisa mengisi **RT dengan huruf** (contoh: `nbbbb`)  
❌ User bisa mengisi **RW dengan huruf** (contoh: `jnn`)  
❌ User bisa mengisi **Kode Pos dengan huruf** (contoh: `bnmnmmm`)  
❌ User bisa mengisi **Desa dengan angka** (contoh: `98778`)  
❌ User bisa mengisi **Kecamatan dengan angka** (contoh: `78866`)  
❌ User bisa mengisi **Provinsi dengan angka** (contoh: `46575757`)

Dan ketika user klik "Lanjut", form langsung pindah ke step berikutnya tanpa warning. Error baru muncul saat submit di step terakhir ke backend.

---

## Solusi yang Diimplementasikan

### 1. ✅ Validasi Real-time saat Mengetik

User **tidak bisa mengetik karakter yang tidak valid**:

```javascript
const set = (field) => (e) => {
  let value = e.target.value;
  
  // NIK - hanya angka
  if (field === 'nik' || field === 'nik_ayah' || field === 'nik_ibu' || field === 'nik_wali') {
    value = value.replace(/\D/g, ''); // Hapus semua non-digit
  }
  
  // RT, RW, Kode Pos - hanya angka
  if (field === 'rt' || field === 'rw' || field === 'kode_pos') {
    value = value.replace(/\D/g, ''); // Hapus semua non-digit
  }
  
  // Jarak KM - hanya angka dan titik desimal
  if (field === 'jarak_km') {
    value = value.replace(/[^\d.]/g, ''); // Hanya angka dan titik
  }
  
  // Nama - hanya huruf, spasi, titik, tanda petik
  if (field === 'nama_lengkap' || field === 'nama_ayah' || field === 'nama_ibu' || field === 'nama_wali') {
    value = value.replace(/[^a-zA-Z\s.\']/g, '');
  }
  
  // Tempat Lahir, Desa, Kecamatan, Kabupaten, Provinsi - hanya huruf dan spasi
  if (field === 'tempat_lahir' || field === 'desa' || field === 'kecamatan' || 
      field === 'kabupaten' || field === 'provinsi') {
    value = value.replace(/[^a-zA-Z\s]/g, '');
  }
  
  setForm(f => ({ ...f, [field]: value }));
};
```

**Hasil:**
- User ketik angka di field Nama → langsung hilang
- User ketik huruf di field NIK → langsung hilang
- User ketik huruf di field RT/RW → langsung hilang
- User ketik angka di field Desa/Kecamatan → langsung hilang
- User tidak perlu menghapus manual

---

### 2. ✅ Validasi sebelum Klik "Lanjut"

Fungsi `validateStep()` diperkuat dengan validasi format:

#### **Step 1 - Data Siswa**

```javascript
if (currentStep === 1) {
  // Validasi Nama Lengkap
  if (!form.nama_lengkap) {
    errors.nama_lengkap = 'Nama lengkap wajib diisi';
  } else if (form.nama_lengkap.length < 3) {
    errors.nama_lengkap = 'Nama lengkap minimal 3 karakter';
  } else if (!/^[a-zA-Z\s.\']+$/.test(form.nama_lengkap)) {
    errors.nama_lengkap = 'Nama hanya boleh mengandung huruf, spasi, titik, dan tanda petik';
  }
  
  // Validasi NIK
  if (!form.nik) {
    errors.nik = 'NIK wajib diisi';
  } else if (!/^\d+$/.test(form.nik)) {
    errors.nik = 'NIK harus berupa angka saja (tanpa huruf)';
  } else if (form.nik.length !== 16) {
    errors.nik = 'NIK harus 16 digit';
  }
  
  // Validasi Tempat Lahir
  if (!form.tempat_lahir) {
    errors.tempat_lahir = 'Tempat lahir wajib diisi';
  } else if (form.tempat_lahir.length < 2) {
    errors.tempat_lahir = 'Tempat lahir minimal 2 karakter';
  } else if (!/^[a-zA-Z\s]+$/.test(form.tempat_lahir)) {
    errors.tempat_lahir = 'Tempat lahir hanya boleh mengandung huruf dan spasi';
  }
}
```

#### **Step 3 - Data Keluarga**

```javascript
if (currentStep === 3) {
  // Validasi Nama Ayah
  if (!form.nama_ayah) {
    errors.nama_ayah = 'Nama ayah wajib diisi';
  } else if (form.nama_ayah.length < 3) {
    errors.nama_ayah = 'Nama ayah minimal 3 karakter';
  } else if (!/^[a-zA-Z\s.\']+$/.test(form.nama_ayah)) {
    errors.nama_ayah = 'Nama ayah hanya boleh mengandung huruf, spasi, titik, dan tanda petik';
  }
  
  // Validasi NIK Ayah (opsional, tapi jika diisi harus valid)
  if (form.nik_ayah && form.nik_ayah.trim() !== '') {
    if (!/^\d+$/.test(form.nik_ayah)) {
      errors.nik_ayah = 'NIK ayah harus berupa angka saja';
    } else if (form.nik_ayah.length !== 16) {
      errors.nik_ayah = 'NIK ayah harus 16 digit';
    }
  }
  
  // ... sama untuk Ibu dan Wali
}
```

---

## Perbandingan Sebelum vs Sesudah

### ❌ SEBELUM FIX:

**Step 1 - Data Siswa:**

| Field | Input User | Hasil |
|-------|-----------|-------|
| NIK | `vgd1ruiuolnklnlk` | ✅ Diterima, bisa klik "Lanjut" |
| Nama | `23445788909` | ✅ Diterima, bisa klik "Lanjut" |
| Tempat Lahir | `56574` | ✅ Diterima, bisa klik "Lanjut" |

**Step 2 - Data Alamat:**

| Field | Input User | Hasil |
|-------|-----------|-------|
| RT | `nbbbb` | ✅ Diterima, bisa klik "Lanjut" |
| RW | `jnn` | ✅ Diterima, bisa klik "Lanjut" |
| Kode Pos | `bnmnmmm` | ✅ Diterima, bisa klik "Lanjut" |
| Desa | `98778` | ✅ Diterima, bisa klik "Lanjut" |
| Kecamatan | `78866` | ✅ Diterima, bisa klik "Lanjut" |
| Provinsi | `46575757` | ✅ Diterima, bisa klik "Lanjut" |

**Error muncul:** Di step terakhir saat submit ke backend ❌ Bad UX

---

### ✅ SESUDAH FIX:

**Step 1 - Data Siswa:**

| Field | Input User | Hasil |
|-------|-----------|-------|
| NIK | User ketik `v` | Langsung hilang, tidak bisa diketik |
| NIK | User ketik `123abc456` | Hanya `123456` yang tersimpan |
| NIK | User isi `12345` lalu klik "Lanjut" | ❌ Error: "NIK harus 16 digit" |
| Nama | User ketik `123` | Langsung hilang, tidak bisa diketik |
| Nama | User isi `Ab` lalu klik "Lanjut" | ❌ Error: "Nama minimal 3 karakter" |
| Tempat Lahir | User ketik `565758` | Langsung hilang, tidak bisa diketik |
| Tempat Lahir | User isi `J` lalu klik "Lanjut" | ❌ Error: "Tempat lahir minimal 2 karakter" |

**Step 2 - Data Alamat:**

| Field | Input User | Hasil |
|-------|-----------|-------|
| RT | User ketik `nbbbb` | Langsung hilang, tidak bisa diketik |
| RW | User ketik `jnn` | Langsung hilang, tidak bisa diketik |
| Kode Pos | User ketik `bnmnmmm` | Langsung hilang, tidak bisa diketik |
| Kode Pos | User isi `123` lalu klik "Lanjut" | ❌ Error: "Kode pos harus 5 digit" |
| Desa | User ketik `98778` | Langsung hilang, tidak bisa diketik |
| Kecamatan | User ketik `78866` | Langsung hilang, tidak bisa diketik |
| Provinsi | User ketik `46575757` | Langsung hilang, tidak bisa diketik |
| Jarak KM | User ketik `abc` | Langsung hilang, tidak bisa diketik |
| Jarak KM | User isi `0` lalu klik "Lanjut" | ❌ Error: "Jarak harus lebih dari 0" |

**Error muncul:** Langsung saat klik "Lanjut" ✅ Good UX

---

## Validasi Lengkap yang Diterapkan

### Data Siswa (Step 1)

| Field | Validasi |
|-------|----------|
| **NIK** | • Wajib diisi<br>• Hanya angka<br>• Tepat 16 digit<br>• Tidak boleh duplikat (cek ke backend) |
| **Nama Lengkap** | • Wajib diisi<br>• Minimal 3 karakter<br>• Hanya huruf, spasi, titik (.), tanda petik (') |
| **Tempat Lahir** | • Wajib diisi<br>• Minimal 2 karakter<br>• Hanya huruf dan spasi |
| **Jenis Kelamin** | • Wajib dipilih |
| **Agama** | • Wajib dipilih |
| **Tanggal Lahir** | • Wajib diisi |

### Data Alamat (Step 2)

| Field | Validasi |
|-------|----------|
| **Alamat** | • Wajib diisi |
| **RT** | • Wajib diisi<br>• Hanya angka |
| **RW** | • Wajib diisi<br>• Hanya angka |
| **Desa/Kelurahan** | • Wajib diisi<br>• Hanya huruf dan spasi |
| **Kecamatan** | • Wajib diisi<br>• Hanya huruf dan spasi |
| **Kabupaten/Kota** | • Wajib diisi<br>• Hanya huruf dan spasi |
| **Provinsi** | • Wajib diisi<br>• Hanya huruf dan spasi |
| **Kode Pos** | • Opsional<br>• Jika diisi: hanya angka, tepat 5 digit |
| **Jarak ke Sekolah** | • Wajib diisi<br>• Hanya angka/desimal (contoh: 1.5)<br>• Harus lebih dari 0 |

### Data Keluarga (Step 3)

| Field | Validasi |
|-------|----------|
| **Nama Ayah** | • Wajib diisi<br>• Minimal 3 karakter<br>• Hanya huruf, spasi, titik (.), tanda petik (') |
| **NIK Ayah** | • Opsional<br>• Jika diisi: hanya angka, tepat 16 digit |
| **Nama Ibu** | • Wajib diisi<br>• Minimal 3 karakter<br>• Hanya huruf, spasi, titik (.), tanda petik (') |
| **NIK Ibu** | • Opsional<br>• Jika diisi: hanya angka, tepat 16 digit |
| **Nama Wali** | • Opsional<br>• Jika diisi: minimal 3 karakter, hanya huruf |
| **NIK Wali** | • Opsional<br>• Jika diisi: hanya angka, tepat 16 digit |

---

## Testing Checklist

### Test Case 1: NIK dengan Huruf
- [ ] Buka form pendaftaran
- [ ] Di field NIK, coba ketik huruf (a, b, c, etc.)
- [ ] **Expected:** Huruf tidak muncul di input field
- [ ] Ketik angka → angka muncul ✅

### Test Case 2: Nama dengan Angka
- [ ] Di field Nama Lengkap, coba ketik angka (1, 2, 3, etc.)
- [ ] **Expected:** Angka tidak muncul di input field
- [ ] Ketik huruf → huruf muncul ✅

### Test Case 3: Tempat Lahir dengan Angka
- [ ] Di field Tempat Lahir, coba ketik angka
- [ ] **Expected:** Angka tidak muncul di input field
- [ ] Ketik huruf → huruf muncul ✅

### Test Case 4: NIK Kurang dari 16 Digit
- [ ] Isi NIK dengan `12345` (5 digit)
- [ ] Klik tombol "Lanjut"
- [ ] **Expected:** Error muncul: "NIK harus 16 digit" ❌
- [ ] Form tidak pindah ke step berikutnya ✅

### Test Case 5: Nama Terlalu Pendek
- [ ] Isi Nama Lengkap dengan `Ab` (2 karakter)
- [ ] Klik tombol "Lanjut"
- [ ] **Expected:** Error muncul: "Nama lengkap minimal 3 karakter" ❌
- [ ] Form tidak pindah ke step berikutnya ✅

### Test Case 6: Data Valid Step 1
- [ ] Isi NIK: `3201234567890123` (16 digit angka)
- [ ] Isi Nama: `Ahmad Rizki`
- [ ] Isi Tempat Lahir: `Jakarta`
- [ ] Pilih Jenis Kelamin dan Agama
- [ ] Isi Tanggal Lahir
- [ ] Klik "Lanjut"
- [ ] **Expected:** Form pindah ke Step 2 ✅

### Test Case 7: RT/RW dengan Huruf (Step 2)
- [ ] Di Step 2, field RT coba ketik huruf (n, b, etc.)
- [ ] **Expected:** Huruf tidak muncul di input field
- [ ] Di field RW coba ketik huruf (j, n, etc.)
- [ ] **Expected:** Huruf tidak muncul di input field
- [ ] Ketik angka → angka muncul ✅

### Test Case 8: Desa/Kecamatan/Provinsi dengan Angka (Step 2)
- [ ] Di field Desa, coba ketik angka (9, 8, 7, etc.)
- [ ] **Expected:** Angka tidak muncul di input field
- [ ] Di field Kecamatan, coba ketik angka
- [ ] **Expected:** Angka tidak muncul di input field
- [ ] Di field Provinsi, coba ketik angka
- [ ] **Expected:** Angka tidak muncul di input field
- [ ] Ketik huruf → huruf muncul ✅

### Test Case 9: Kode Pos dengan Huruf (Step 2)
- [ ] Di field Kode Pos, coba ketik huruf (b, n, m, etc.)
- [ ] **Expected:** Huruf tidak muncul di input field
- [ ] Ketik angka → angka muncul ✅

### Test Case 10: Kode Pos Tidak Tepat 5 Digit (Step 2)
- [ ] Isi Kode Pos dengan `123` (3 digit)
- [ ] Klik "Lanjut"
- [ ] **Expected:** Error muncul: "Kode pos harus 5 digit" ❌
- [ ] Form tidak pindah ke step berikutnya ✅

### Test Case 11: Jarak KM dengan Huruf (Step 2)
- [ ] Di field Jarak KM, coba ketik huruf
- [ ] **Expected:** Huruf tidak muncul di input field
- [ ] Ketik angka dan titik (1.5) → muncul ✅

### Test Case 12: Data Valid Step 2
- [ ] Isi Alamat lengkap
- [ ] Isi RT: `001` (angka)
- [ ] Isi RW: `002` (angka)
- [ ] Isi Desa: `Sukamaju` (huruf)
- [ ] Isi Kecamatan: `Cibinong` (huruf)
- [ ] Isi Kabupaten: `Bogor` (huruf)
- [ ] Isi Provinsi: `Jawa Barat` (huruf)
- [ ] Isi Kode Pos: `16914` (5 digit)
- [ ] Isi Jarak: `1.5` (angka desimal)
- [ ] Klik "Lanjut"
- [ ] **Expected:** Form pindah ke Step 3 ✅

---

## Jawaban untuk Pertanyaan

**Q: Kenapa pas klik "Lanjut" malah lanjut? Padahal isinya seperti itu (NIK huruf, nama angka, tempat lahir angka)?**

**A:** Karena sebelumnya **frontend tidak memvalidasi format data** sebelum pindah step. Sekarang sudah diperbaiki dengan 2 layer validasi:

1. **Real-time validation:** User tidak bisa mengetik karakter yang tidak valid
2. **Submit validation:** Sebelum pindah step, semua field dicek formatnya

Jadi sekarang kalau user coba isi data yang salah dan klik "Lanjut", akan muncul error dan form tidak akan pindah ke step berikutnya.

---

## File yang Dimodifikasi

✅ **frontend/src/pages/Pendaftaran.jsx**
- Menambahkan real-time input filtering di function `set()`
- Memperkuat validasi di function `validateStep()`
- Menambahkan validasi format untuk:
  - NIK (hanya angka, 16 digit)
  - Nama (hanya huruf, min 3 karakter)
  - Tempat Lahir (hanya huruf, min 2 karakter)
  - NIK Orang Tua (opsional, tapi jika diisi harus valid)

---

## Backend vs Frontend Validation

| Layer | Fungsi | Timing |
|-------|--------|--------|
| **Frontend** | Mencegah input yang salah, memberikan feedback cepat | Real-time + sebelum pindah step |
| **Backend** | Memastikan data yang masuk database valid (final check) | Saat submit form lengkap |

Kedua layer ini bekerja sama untuk memastikan **data quality** dan **user experience** yang baik.

---

## Kesimpulan

✅ User tidak bisa mengetik karakter yang tidak valid  
✅ Form tidak bisa "Lanjut" jika data belum sesuai format  
✅ Error muncul lebih cepat (sebelum pindah step)  
✅ Backend tetap memvalidasi sebagai final check  
✅ Data di database terjamin valid  

**Masalah sudah teratasi! 🎉**
