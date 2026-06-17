# Sistem Seleksi Otomatis PPDB

## Kriteria Seleksi

Sistem seleksi otomatis menggunakan kriteria berikut:

### 1. Persyaratan Usia
- **Minimal**: 6 tahun pada tanggal 1 Juli tahun ajaran
- **Prioritas**: Usia 7 tahun atau lebih (lebih tua = prioritas lebih tinggi)
- **Tanggal Referensi**: 1 Juli tahun ajaran yang bersangkutan

### 2. Kuota Penerimaan
- **Maksimal**: 60 siswa per tahun ajaran
- Siswa dengan usia lebih tua akan diprioritaskan

### 3. Proses Seleksi
1. Sistem menghitung usia setiap pendaftar pada tanggal 1 Juli
2. Pendaftar dengan usia < 6 tahun akan ditolak otomatis
3. Pendaftar yang memenuhi syarat diurutkan berdasarkan usia (tertua ke termuda)
4. 60 pendaftar teratas akan diterima
5. Sisanya akan ditolak dengan alasan "kuota penuh"

## Cara Menggunakan

### 1. Via API

#### Endpoint
```
POST /api/v2/siswa/seleksi/otomatis
```

#### Query Parameters
- `tahun_ajaran` (required): Tahun ajaran yang akan diseleksi (format: "2024/2025")
- `kuota` (optional): Jumlah maksimal siswa yang diterima (default: 60)

#### Contoh Request
```bash
curl -X POST "http://localhost:8000/api/v2/siswa/seleksi/otomatis?tahun_ajaran=2024/2025&kuota=60"
```

#### Response
```json
{
  "message": "Proses seleksi selesai",
  "tahun_ajaran": "2024/2025",
  "kuota": 60,
  "hasil": {
    "diterima": [
      {
        "nomor_pendaftaran": "PPDB202420250001",
        "nama": "Ahmad Rizki",
        "usia": 7.5
      }
    ],
    "ditolak_usia": [
      {
        "nama": "Budi Santoso",
        "usia": 5.8,
        "alasan": "Usia kurang dari 6 tahun (usia: 5.8 tahun)"
      }
    ],
    "ditolak_kuota": [
      {
        "nomor_pendaftaran": "PPDB202420250065",
        "nama": "Citra Dewi",
        "usia": 6.2
      }
    ],
    "total_diterima": 60,
    "total_ditolak": 25
  }
}
```

### 2. Via Script Testing

#### Membuat Data Test
```bash
python test_seleksi_otomatis.py create-test
```

Script ini akan membuat data test dengan berbagai usia:
- Usia 5.0 tahun (ditolak - kurang dari 6 tahun)
- Usia 5.5 tahun (ditolak - kurang dari 6 tahun)
- Usia 6.0 tahun (diterima - prioritas rendah)
- Usia 6.5 tahun (diterima)
- Usia 7.0 tahun (diterima - prioritas tinggi)
- Usia 7.5 tahun (diterima - prioritas tinggi)
- Usia 8.0 tahun (diterima - prioritas tinggi)

#### Menjalankan Seleksi
```bash
python test_seleksi_otomatis.py
```

Script ini akan:
1. Menampilkan statistik sebelum seleksi
2. Menampilkan sample data pendaftar
3. Meminta konfirmasi untuk menjalankan seleksi
4. Menjalankan proses seleksi otomatis
5. Menampilkan hasil seleksi (diterima/ditolak)
6. Menampilkan statistik setelah seleksi

## Perhitungan Usia

### Formula
```python
usia = (tanggal_referensi - tanggal_lahir).days / 365.25
```

### Contoh
- Tanggal Lahir: 15 Agustus 2017
- Tanggal Referensi: 1 Juli 2024
- Usia: (1 Juli 2024 - 15 Agustus 2017) / 365.25 = 6.88 tahun

### Tanggal Referensi
Tanggal referensi adalah **1 Juli** dari tahun pertama tahun ajaran.

Contoh:
- Tahun Ajaran: 2024/2025 → Tanggal Referensi: 1 Juli 2024
- Tahun Ajaran: 2025/2026 → Tanggal Referensi: 1 Juli 2025

## Status Pendaftaran

Setelah proses seleksi, status pendaftaran akan diupdate:

### Status: `verified` (Diterima)
- Usia ≥ 6 tahun pada 1 Juli
- Masuk dalam kuota (60 siswa teratas)
- Catatan: "Diterima - Usia: X.XX tahun pada 1 Juli"

### Status: `rejected` (Ditolak)

#### Alasan 1: Usia Tidak Memenuhi
- Usia < 6 tahun pada 1 Juli
- Catatan: "Usia kurang dari 6 tahun (usia: X.XX tahun)"

#### Alasan 2: Kuota Penuh
- Usia ≥ 6 tahun tetapi tidak masuk 60 teratas
- Catatan: "Ditolak - Kuota penuh (usia: X.XX tahun)"

## Prioritas Seleksi

Urutan prioritas dari tertinggi ke terendah:

1. **Usia 8+ tahun** - Prioritas tertinggi
2. **Usia 7-8 tahun** - Prioritas tinggi
3. **Usia 6-7 tahun** - Prioritas sedang
4. **Usia 6 tahun** - Prioritas rendah (tetapi masih memenuhi syarat)
5. **Usia < 6 tahun** - Ditolak otomatis

Jika ada siswa dengan usia yang sama, yang mendaftar lebih dulu (tanggal lahir lebih awal) akan diprioritaskan.

## Integrasi dengan Dashboard

### Menampilkan Tombol Seleksi
Tambahkan tombol di dashboard admin untuk menjalankan seleksi:

```jsx
<button onClick={handleSeleksiOtomatis}>
  Proses Seleksi Otomatis
</button>
```

### Handler Function
```javascript
const handleSeleksiOtomatis = async () => {
  const tahunAjaran = "2024/2025";
  const kuota = 60;
  
  const confirm = window.confirm(
    `Jalankan seleksi otomatis untuk tahun ajaran ${tahunAjaran}?\n` +
    `Kuota: ${kuota} siswa\n\n` +
    `Proses ini akan mengubah status pendaftaran yang masih pending.`
  );
  
  if (!confirm) return;
  
  try {
    const response = await fetch(
      `/api/v2/siswa/seleksi/otomatis?tahun_ajaran=${tahunAjaran}&kuota=${kuota}`,
      { method: 'POST' }
    );
    
    const result = await response.json();
    
    alert(
      `Seleksi selesai!\n\n` +
      `Diterima: ${result.hasil.total_diterima} siswa\n` +
      `Ditolak: ${result.hasil.total_ditolak} siswa`
    );
    
    // Refresh data
    fetchData();
  } catch (error) {
    alert('Error: ' + error.message);
  }
};
```

## Catatan Penting

1. **Backup Data**: Selalu backup database sebelum menjalankan seleksi otomatis
2. **Irreversible**: Proses seleksi akan mengubah status pendaftaran secara permanen
3. **Pending Only**: Hanya pendaftaran dengan status `pending` yang akan diproses
4. **Tahun Ajaran**: Pastikan parameter tahun ajaran sesuai dengan data yang ada
5. **Kuota Fleksibel**: Kuota dapat disesuaikan sesuai kebutuhan (default: 60)

## Troubleshooting

### Error: "No pending registrations found"
- Pastikan ada pendaftaran dengan status `pending` untuk tahun ajaran yang dipilih
- Cek dengan endpoint: `GET /api/v2/siswa/?status=pending&tahun_ajaran=2024/2025`

### Hasil Tidak Sesuai Ekspektasi
- Periksa tanggal lahir siswa di database
- Verifikasi perhitungan usia dengan formula di atas
- Cek apakah tahun ajaran sudah benar

### Kuota Tidak Terpenuhi
- Jika jumlah pendaftar yang memenuhi syarat < kuota, semua akan diterima
- Tidak ada error, sistem akan menerima semua yang memenuhi syarat usia
