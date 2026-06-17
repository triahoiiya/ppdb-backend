# Cara Menggunakan Sistem Seleksi Otomatis

## Ringkasan

Sistem seleksi otomatis PPDB akan memproses pendaftaran berdasarkan:
- ✓ Minimal usia 6 tahun pada 1 Juli
- ✓ Prioritas usia 7 tahun atau lebih (lebih tua = prioritas lebih tinggi)
- ✓ Kuota maksimal 60 siswa

## Cara Menggunakan via Dashboard

### 1. Login ke Dashboard Admin
```
http://localhost:5173/login
```

### 2. Klik Tombol "Seleksi Otomatis"
- Tombol berada di bagian atas tabel data pendaftar
- Tombol akan disabled jika tidak ada pendaftaran pending

### 3. Konfirmasi Proses
- Sistem akan menampilkan dialog konfirmasi
- Baca kriteria seleksi dengan teliti
- Klik OK untuk melanjutkan

### 4. Lihat Hasil
- Sistem akan menampilkan hasil seleksi
- Jumlah siswa yang diterima dan ditolak
- Rincian alasan penolakan

### 5. Refresh Data
- Data akan otomatis di-refresh
- Status pendaftaran akan berubah:
  - `verified` = Diterima
  - `rejected` = Ditolak

## Cara Menggunakan via API

### Endpoint
```
POST /api/v2/siswa/seleksi/otomatis
```

### Parameter
- `tahun_ajaran` (required): "2024/2025"
- `kuota` (optional): 60 (default)

### Contoh cURL
```bash
curl -X POST "http://localhost:8000/api/v2/siswa/seleksi/otomatis?tahun_ajaran=2024/2025&kuota=60"
```

### Contoh Python
```python
import requests

response = requests.post(
    "http://localhost:8000/api/v2/siswa/seleksi/otomatis",
    params={
        "tahun_ajaran": "2024/2025",
        "kuota": 60
    }
)

hasil = response.json()
print(f"Diterima: {hasil['hasil']['total_diterima']}")
print(f"Ditolak: {hasil['hasil']['total_ditolak']}")
```

## Testing dengan Script

### 1. Buat Data Test
```bash
python test_seleksi_otomatis.py create-test
```

Ini akan membuat 7 data test dengan berbagai usia (5-8 tahun).

### 2. Jalankan Seleksi
```bash
python test_seleksi_otomatis.py
```

Script akan:
1. Menampilkan statistik sebelum seleksi
2. Menampilkan sample data pendaftar
3. Meminta konfirmasi
4. Menjalankan seleksi
5. Menampilkan hasil detail
6. Menampilkan statistik setelah seleksi

## Hasil Seleksi

### Status: DITERIMA (verified)
- Usia ≥ 6 tahun pada 1 Juli
- Masuk dalam 60 siswa teratas (berdasarkan usia)
- Catatan: "Diterima - Usia: X.XX tahun pada 1 Juli"

### Status: DITOLAK (rejected)

#### Alasan 1: Usia Tidak Memenuhi
- Usia < 6 tahun pada 1 Juli
- Catatan: "Usia kurang dari 6 tahun (usia: X.XX tahun)"

#### Alasan 2: Kuota Penuh
- Usia ≥ 6 tahun tetapi tidak masuk 60 teratas
- Catatan: "Ditolak - Kuota penuh (usia: X.XX tahun)"

## Contoh Perhitungan Usia

### Siswa A
- Tanggal Lahir: 15 Agustus 2017
- Tanggal Referensi: 1 Juli 2024
- Usia: 6.88 tahun
- Status: **DITERIMA** ✓

### Siswa B
- Tanggal Lahir: 10 September 2018
- Tanggal Referensi: 1 Juli 2024
- Usia: 5.81 tahun
- Status: **DITOLAK** (usia < 6 tahun) ✗

### Siswa C
- Tanggal Lahir: 20 Juni 2017
- Tanggal Referensi: 1 Juli 2024
- Usia: 7.03 tahun
- Status: **DITERIMA** (prioritas tinggi) ✓

## Tips

1. **Backup Database**: Selalu backup sebelum menjalankan seleksi
2. **Cek Data**: Pastikan tanggal lahir siswa sudah benar
3. **Tahun Ajaran**: Sesuaikan parameter tahun_ajaran dengan data
4. **Kuota Fleksibel**: Kuota bisa disesuaikan (tidak harus 60)
5. **Pending Only**: Hanya status pending yang akan diproses

## Troubleshooting

### Tombol Disabled
- Pastikan ada pendaftaran dengan status pending
- Refresh halaman dashboard

### Error saat Proses
- Cek koneksi ke backend (http://localhost:8000)
- Lihat console browser untuk error detail
- Cek log backend

### Hasil Tidak Sesuai
- Verifikasi tanggal lahir di database
- Cek perhitungan usia manual
- Pastikan tahun ajaran benar

## Kontak

Jika ada pertanyaan atau masalah, hubungi administrator sistem.
