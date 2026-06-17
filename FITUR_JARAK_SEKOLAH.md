# FITUR PERHITUNGAN JARAK KE SEKOLAH

## 📍 Cara Kerja Sistem

Sistem **otomatis menghitung jarak** dari tempat tinggal siswa ke sekolah saat pendaftaran menggunakan teknologi **Geocoding**.

---

## 🔄 Alur Proses

```
[Calon Siswa Mengisi Form Pendaftaran]
   |
   v
Input Alamat Lengkap:
- Alamat/Jalan
- RT/RW
- Desa/Kelurahan
- Kecamatan
- Kabupaten/Kota
- Provinsi
- Kode Pos
   |
   v
[Klik Tombol "Daftar"]
   |
   v
Backend menerima data alamat
   |
   v
Sistem memanggil fungsi: get_jarak_ke_sekolah()
   |
   v
┌─────────────────────────────────────────┐
│  PROSES GEOCODING (Otomatis)            │
├─────────────────────────────────────────┤
│  1. Gabungkan alamat menjadi query:     │
│     "{Desa}, {Kecamatan}, {Kabupaten},  │
│      {Provinsi}, Indonesia"             │
│                                         │
│  2. Kirim request ke Nominatim API      │
│     (OpenStreetMap - GRATIS)            │
│                                         │
│  3. Terima koordinat (Latitude, Lon)    │
│     Contoh: -6.9175, 107.6191          │
└─────────────────────────────────────────┘
   |
   v
Sistem hitung jarak menggunakan Haversine Formula:
   |
   v
┌─────────────────────────────────────────┐
│  HAVERSINE FORMULA                      │
├─────────────────────────────────────────┤
│  Input:                                 │
│  - Koordinat Siswa (lat1, lon1)        │
│  - Koordinat Sekolah (lat2, lon2)      │
│                                         │
│  Rumus:                                 │
│  R = 6371 km (radius bumi)             │
│  dlat = lat2 - lat1                    │
│  dlon = lon2 - lon1                    │
│  a = sin²(dlat/2) + cos(lat1) *        │
│      cos(lat2) * sin²(dlon/2)          │
│  c = 2 * atan2(√a, √(1-a))            │
│  jarak = R * c                         │
│                                         │
│  Output: Jarak dalam KM (2 desimal)    │
└─────────────────────────────────────────┘
   |
   v
Sistem simpan ke database:
- Tabel: alamat
- Field: latitude, longitude, jarak_km
   |
   v
[Data Tersimpan]
   |
   v
Jarak ditampilkan di:
1. Dashboard Admin (saat verifikasi)
2. Halaman Cek Hasil (untuk siswa)
```

---

## 💻 Implementasi Teknis

### 1. Backend (Python)

**File**: `app/utils/geocoder.py`

```python
# Koordinat Sekolah (Update sesuai lokasi sebenarnya)
SEKOLAH_LAT = -6.9175   # Latitude sekolah
SEKOLAH_LON = 107.6191  # Longitude sekolah

def geocode_alamat(alamat, desa, kecamatan, kabupaten, provinsi):
    """
    Konversi alamat ke koordinat menggunakan Nominatim API
    Returns: (latitude, longitude) atau None
    """
    query = f"{desa}, {kecamatan}, {kabupaten}, {provinsi}, Indonesia"
    # Request ke OpenStreetMap Nominatim
    # ...
    return (lat, lon)

def hitung_jarak_km(lat1, lon1, lat2, lon2):
    """
    Hitung jarak menggunakan Haversine Formula
    Returns: jarak dalam km (2 desimal)
    """
    R = 6371  # Radius bumi dalam km
    # Haversine calculation
    # ...
    return jarak_km

def get_jarak_ke_sekolah(desa, kecamatan, kabupaten, provinsi, alamat):
    """
    Main function: Geocode + Hitung Jarak
    Returns: {latitude, longitude, jarak_km}
    """
    coords = geocode_alamat(alamat, desa, kecamatan, kabupaten, provinsi)
    if coords:
        lat, lon = coords
        jarak = hitung_jarak_km(lat, lon, SEKOLAH_LAT, SEKOLAH_LON)
        return {
            "latitude": lat,
            "longitude": lon,
            "jarak_km": jarak
        }
    return {
        "latitude": None,
        "longitude": None,
        "jarak_km": None
    }
```

### 2. Pemanggilan saat Pendaftaran

**File**: `app/modules/siswa/service_v2.py`

```python
def create_pendaftaran(db: Session, data: PendaftaranInput):
    # ... validasi data ...
    
    # Hitung jarak ke sekolah (OTOMATIS)
    from app.utils.geocoder import get_jarak_ke_sekolah
    geo = get_jarak_ke_sekolah(
        desa=data.alamat.desa,
        kecamatan=data.alamat.kecamatan,
        kabupaten=data.alamat.kabupaten,
        provinsi=data.alamat.provinsi,
        alamat=data.alamat.alamat,
    )
    
    # Simpan ke database
    db.execute(text("""
        INSERT INTO alamat (
            id_siswa, alamat, rt, rw, desa, kecamatan, 
            kabupaten, provinsi, kode_pos, 
            latitude, longitude, jarak_km
        ) VALUES (
            :id_siswa, :alamat, :rt, :rw, :desa, :kecamatan,
            :kabupaten, :provinsi, :kode_pos,
            :latitude, :longitude, :jarak_km
        )
    """), {
        'id_siswa': siswa_id,
        # ... data alamat ...
        'latitude': geo['latitude'],
        'longitude': geo['longitude'],
        'jarak_km': geo['jarak_km'],
    })
```

### 3. Tampilan di Frontend

**File**: `frontend/src/pages/CekHasil.jsx`

```jsx
// Data yang ditampilkan
[
  ['Nomor Pendaftaran', hasil.data.nomor_pendaftaran],
  ['Nama Lengkap', hasil.data.nama_lengkap],
  ['NIK', hasil.data.nik],
  ['Jenis Kelamin', hasil.data.jenis_kelamin],
  ['Tempat, Tanggal Lahir', `${hasil.data.tempat_lahir}, ...`],
  ['Usia (per 1 Juli)', `${hasil.data.usia} tahun`],
  ['Alamat', hasil.data.alamat_singkat],           // ← BARU
  ['Jarak ke Sekolah', `${hasil.data.jarak_km} km`], // ← BARU
  ['Tahun Ajaran', hasil.data.tahun_ajaran],
  // ...
]
```

---

## 🗄️ Database Schema

### Tabel: `alamat`

```sql
CREATE TABLE alamat (
    id INT PRIMARY KEY AUTO_INCREMENT,
    id_siswa INT NOT NULL,
    alamat VARCHAR(255),
    rt VARCHAR(10),
    rw VARCHAR(10),
    desa VARCHAR(100),
    kecamatan VARCHAR(100),
    kabupaten VARCHAR(100),
    provinsi VARCHAR(100),
    kode_pos VARCHAR(10),
    latitude DECIMAL(10, 8),      -- Koordinat Latitude
    longitude DECIMAL(11, 8),     -- Koordinat Longitude
    jarak_km DECIMAL(6, 2),       -- Jarak dalam KM
    FOREIGN KEY (id_siswa) REFERENCES siswa(id)
);
```

**Contoh Data**:
```
id_siswa: 1
alamat: Jl. Merdeka No. 123
desa: Sukamaju
kecamatan: Cikarang Utara
kabupaten: Bekasi
provinsi: Jawa Barat
latitude: -6.2615
longitude: 107.1534
jarak_km: 12.45
```

---

## 🌐 API yang Digunakan

### Nominatim (OpenStreetMap)

- **URL**: https://nominatim.openstreetmap.org/search
- **Biaya**: GRATIS (Open Source)
- **Rate Limit**: 1 request/second
- **Tidak perlu API Key**

**Contoh Request**:
```
GET https://nominatim.openstreetmap.org/search?
    q=Sukamaju, Cikarang Utara, Bekasi, Jawa Barat, Indonesia
    &format=json
    &limit=1
    &countrycodes=id
```

**Contoh Response**:
```json
[
  {
    "lat": "-6.2615",
    "lon": "107.1534",
    "display_name": "Sukamaju, Cikarang Utara, Bekasi, Jawa Barat, Indonesia"
  }
]
```

---

## ⚙️ Konfigurasi

### Update Koordinat Sekolah

Edit file: `app/utils/geocoder.py`

```python
# ── Koordinat sekolah (update sesuai lokasi sekolah) ──
SEKOLAH_LAT = -6.9175   # ← Ganti dengan latitude sekolah
SEKOLAH_LON = 107.6191  # ← Ganti dengan longitude sekolah
```

**Cara mendapatkan koordinat sekolah**:
1. Buka Google Maps
2. Cari lokasi sekolah
3. Klik kanan pada pin lokasi
4. Pilih koordinat yang muncul (akan otomatis copy)
5. Format: `Latitude, Longitude`
   Contoh: `-6.917464, 107.619123`

---

## 📊 Kegunaan Data Jarak

### 1. Untuk Admin
- **Verifikasi data**: Memastikan alamat siswa valid
- **Prioritas seleksi**: Bisa digunakan sebagai kriteria tambahan
- **Analisis zonasi**: Mengetahui sebaran siswa berdasarkan jarak

### 2. Untuk Siswa
- **Transparansi**: Siswa tahu jarak rumah ke sekolah
- **Perencanaan**: Membantu persiapan transportasi
- **Informasi**: Data tambahan saat cek hasil

### 3. Untuk Sistem
- **Otomatis**: Tidak perlu input manual
- **Akurat**: Menggunakan koordinat GPS
- **Konsisten**: Semua data dihitung dengan metode yang sama

---

## 🔍 Troubleshooting

### Jarak tidak muncul (NULL)

**Penyebab**:
1. Alamat tidak lengkap
2. Geocoding gagal (alamat tidak ditemukan)
3. Koneksi internet bermasalah

**Solusi**:
1. Pastikan alamat lengkap (minimal: Desa, Kecamatan, Kabupaten, Provinsi)
2. Cek log error di backend
3. Coba geocode manual di: https://nominatim.openstreetmap.org/

### Jarak tidak akurat

**Penyebab**:
1. Koordinat sekolah salah
2. Alamat siswa tidak spesifik (hanya sampai kecamatan)

**Solusi**:
1. Update koordinat sekolah di `geocoder.py`
2. Minta siswa input alamat lebih detail

### Geocoding lambat

**Penyebab**:
- Rate limit Nominatim (1 request/second)

**Solusi**:
- Sudah ada timeout 5 detik
- Jika gagal, jarak akan NULL (tidak menghentikan pendaftaran)

---

## 📈 Statistik & Analisis

### Query untuk Analisis Jarak

```sql
-- Rata-rata jarak siswa ke sekolah
SELECT AVG(jarak_km) as rata_rata_jarak
FROM alamat
WHERE jarak_km IS NOT NULL;

-- Distribusi siswa berdasarkan jarak
SELECT 
    CASE 
        WHEN jarak_km < 1 THEN '< 1 km'
        WHEN jarak_km < 3 THEN '1-3 km'
        WHEN jarak_km < 5 THEN '3-5 km'
        WHEN jarak_km < 10 THEN '5-10 km'
        ELSE '> 10 km'
    END as kategori_jarak,
    COUNT(*) as jumlah_siswa
FROM alamat
WHERE jarak_km IS NOT NULL
GROUP BY kategori_jarak
ORDER BY MIN(jarak_km);

-- Siswa terjauh
SELECT s.nama_lengkap, a.desa, a.kecamatan, a.jarak_km
FROM siswa s
JOIN alamat a ON s.id = a.id_siswa
WHERE a.jarak_km IS NOT NULL
ORDER BY a.jarak_km DESC
LIMIT 10;
```

---

## ✅ Keuntungan Sistem Otomatis

### Dibanding Input Manual Lintang/Bujur:

| Aspek | Otomatis (Sekarang) | Manual Lintang/Bujur |
|-------|---------------------|----------------------|
| **User Experience** | ✅ Mudah (input alamat biasa) | ❌ Sulit (harus cari koordinat) |
| **Akurasi** | ✅ Tinggi (dari OSM) | ⚠️ Tergantung user |
| **Kecepatan** | ✅ Cepat (otomatis) | ❌ Lambat (manual) |
| **Error Rate** | ✅ Rendah | ❌ Tinggi (salah input) |
| **Maintenance** | ✅ Tidak perlu edukasi user | ❌ Perlu tutorial |

### Dibanding Tidak Ada Perhitungan Jarak:

✅ **Transparansi**: Siswa dan admin tahu jarak sebenarnya  
✅ **Data Lengkap**: Informasi tambahan untuk analisis  
✅ **Otomatis**: Tidak perlu effort tambahan  
✅ **Gratis**: Menggunakan API open source  

---

## 🎯 Kesimpulan

Sistem perhitungan jarak ke sekolah sudah **terintegrasi penuh** dan bekerja **otomatis**:

1. ✅ Saat pendaftaran → Sistem otomatis geocode alamat
2. ✅ Sistem hitung jarak → Menggunakan Haversine Formula
3. ✅ Data tersimpan → Di database tabel `alamat`
4. ✅ Ditampilkan → Di halaman Cek Hasil dan Dashboard Admin

**Tidak perlu input manual lintang/bujur** - Sistem sudah optimal! 🚀

---

**Dibuat untuk**: Sistem PPDB SD  
**Teknologi**: Python + Nominatim API + Haversine Formula  
**Status**: ✅ Aktif dan Berfungsi
