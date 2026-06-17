# Dokumentasi Validasi Input PPDB

## Ringkasan
Sistem PPDB menggunakan **Pydantic** untuk validasi data input. Setiap field memiliki aturan validasi yang ketat untuk memastikan data yang masuk sesuai format.

---

## Validasi Data Siswa

### 1. NIK (Nomor Induk Kependudukan)
- **Wajib diisi**
- **Harus 16 digit angka**
- **Tidak boleh mengandung huruf**
- **Contoh Valid:** `3201234567890123`
- **Contoh Invalid:** 
  - `dcbvnmhkjljjlk` ❌ (huruf)
  - `12345` ❌ (kurang dari 16 digit)
  - `12345678901234567` ❌ (lebih dari 16 digit)

**Validasi:**
```python
@field_validator('nik')
def validate_nik(cls, v):
    if not v.isdigit():
        raise ValueError('NIK harus berupa 16 digit angka')
    if len(v) != 16:
        raise ValueError('NIK harus 16 digit')
    return v
```

---

### 2. Nama Lengkap
- **Wajib diisi**
- **Minimal 3 karakter, maksimal 100 karakter**
- **Hanya boleh huruf, spasi, titik (.), dan tanda petik (')**
- **Contoh Valid:** `Ahmad Rizki`, `Maria D'Angelo`, `Dr. Budi Santoso`
- **Contoh Invalid:**
  - `1223454567878` ❌ (angka)
  - `Ab` ❌ (kurang dari 3 karakter)
  - `Ahmad123` ❌ (mengandung angka)

**Validasi:**
```python
@field_validator('nama_lengkap')
def validate_nama(cls, v):
    if not re.match(r'^[a-zA-Z\s.\']+$', v):
        raise ValueError('Nama lengkap hanya boleh mengandung huruf, spasi, titik, dan tanda petik')
    return v.strip()
```

---

### 3. Tempat Lahir
- **Wajib diisi**
- **Minimal 2 karakter, maksimal 50 karakter**
- **Hanya boleh huruf dan spasi**
- **Contoh Valid:** `Jakarta`, `Bandung`, `Kota Malang`
- **Contoh Invalid:**
  - `565758` ❌ (angka)
  - `Jakarta123` ❌ (mengandung angka)
  - `J` ❌ (kurang dari 2 karakter)

**Validasi:**
```python
@field_validator('tempat_lahir')
def validate_tempat_lahir(cls, v):
    if not re.match(r'^[a-zA-Z\s]+$', v):
        raise ValueError('Tempat lahir hanya boleh mengandung huruf dan spasi')
    return v.strip()
```

---

### 4. Jenis Kelamin
- **Wajib diisi**
- **Hanya menerima:** `L`, `P`, `Laki-laki`, atau `Perempuan`
- **Contoh Valid:** `L`, `Laki-laki`
- **Contoh Invalid:** `Male` ❌, `1` ❌

**Validasi:**
```python
@field_validator('jenis_kelamin')
def validate_jenis_kelamin(cls, v):
    if v not in ['L', 'P', 'Laki-laki', 'Perempuan']:
        raise ValueError('Jenis kelamin harus L (Laki-laki) atau P (Perempuan)')
    return v
```

---

## Validasi Data Orang Tua / Wali

### Nama Orang Tua/Wali
- **Wajib diisi**
- **Minimal 3 karakter, maksimal 100 karakter**
- **Hanya boleh huruf, spasi, titik (.), dan tanda petik (')**
- **Sama seperti validasi nama siswa**

### NIK Orang Tua/Wali
- **Opsional** (boleh kosong)
- **Jika diisi, harus 16 digit angka**
- **Contoh Valid:** `3201234567890123` atau kosong
- **Contoh Invalid:** `12345` ❌, `abc123` ❌

---

## Response Error dari FastAPI

Ketika validasi gagal, FastAPI akan mengembalikan response dengan status **422 Unprocessable Entity** dan detail error:

### Contoh Response Error - NIK dengan Huruf:
```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "siswa", "nik"],
      "msg": "Value error, NIK harus berupa 16 digit angka",
      "input": "dcbvnmhkjljjlk"
    }
  ]
}
```

### Contoh Response Error - Nama dengan Angka:
```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "siswa", "nama_lengkap"],
      "msg": "Value error, Nama lengkap hanya boleh mengandung huruf, spasi, titik, dan tanda petik",
      "input": "1223454567878"
    }
  ]
}
```

### Contoh Response Error - Tempat Lahir dengan Angka:
```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "siswa", "tempat_lahir"],
      "msg": "Value error, Tempat lahir hanya boleh mengandung huruf dan spasi",
      "input": "565758"
    }
  ]
}
```

---

## Pertanyaan & Jawaban

### Q: Jika pengguna memasukkan NIK dengan huruf, bagaimana FastAPI menanganinya?
**A:** FastAPI akan melakukan validasi tipe data melalui Pydantic. Karena NIK memiliki validator khusus yang memeriksa apakah semua karakter adalah digit, sistem akan **menolak input** dan menampilkan pesan error: `"NIK harus berupa 16 digit angka"`.

### Q: Jika pengguna memasukkan nama dengan angka, bagaimana FastAPI menanganinya?
**A:** FastAPI akan menolak input tersebut dan menampilkan pesan error: `"Nama lengkap hanya boleh mengandung huruf, spasi, titik, dan tanda petik"`.

### Q: Jika pengguna memasukkan tempat lahir dengan angka, bagaimana FastAPI menanganinya?
**A:** FastAPI akan menolak input tersebut dan menampilkan pesan error: `"Tempat lahir hanya boleh mengandung huruf dan spasi"`.

### Q: Apakah validasi ini terjadi di backend atau frontend?
**A:** Validasi ini terjadi di **backend (FastAPI)** menggunakan Pydantic. Frontend sebaiknya juga menambahkan validasi HTML5 atau JavaScript untuk memberikan feedback lebih cepat kepada user sebelum data dikirim ke server.

---

## Rekomendasi Frontend

Untuk meningkatkan user experience, frontend sebaiknya menambahkan validasi HTML5:

### Input NIK:
```html
<input 
  type="text" 
  pattern="[0-9]{16}" 
  title="NIK harus 16 digit angka"
  maxlength="16"
  required
/>
```

### Input Nama:
```html
<input 
  type="text" 
  pattern="[a-zA-Z\s.']+" 
  title="Nama hanya boleh huruf, spasi, titik, dan tanda petik"
  minlength="3"
  maxlength="100"
  required
/>
```

### Input Tempat Lahir:
```html
<input 
  type="text" 
  pattern="[a-zA-Z\s]+" 
  title="Tempat lahir hanya boleh huruf dan spasi"
  minlength="2"
  maxlength="50"
  required
/>
```

---

## Testing Validasi

### Test Case 1: NIK dengan huruf
**Input:** `dcbvnmhkjljjlk`  
**Expected:** Error 422 - "NIK harus berupa 16 digit angka"

### Test Case 2: Nama dengan angka
**Input:** `1223454567878`  
**Expected:** Error 422 - "Nama lengkap hanya boleh mengandung huruf, spasi, titik, dan tanda petik"

### Test Case 3: Tempat lahir dengan angka
**Input:** `565758`  
**Expected:** Error 422 - "Tempat lahir hanya boleh mengandung huruf dan spasi"

### Test Case 4: Data valid
**Input:**
- NIK: `3201234567890123`
- Nama: `Ahmad Rizki`
- Tempat Lahir: `Jakarta`

**Expected:** Status 200 - Pendaftaran berhasil

---

## Kesimpulan

Dengan implementasi validasi Pydantic ini:
✅ NIK hanya menerima 16 digit angka  
✅ Nama hanya menerima huruf dan karakter tertentu  
✅ Tempat lahir hanya menerima huruf  
✅ FastAPI otomatis menolak input yang tidak sesuai format  
✅ User mendapat feedback error yang jelas  

**Validasi backend ini memastikan integritas data di database dan mencegah data tidak valid tersimpan.**
