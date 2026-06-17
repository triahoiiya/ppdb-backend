# API Endpoint: Seleksi Otomatis

## Endpoint

```
POST /api/v2/siswa/seleksi/otomatis
```

## Deskripsi

Endpoint ini melakukan proses seleksi otomatis untuk penerimaan siswa baru berdasarkan kriteria usia dan kuota yang ditentukan.

## Query Parameters

| Parameter | Type | Required | Default | Deskripsi |
|-----------|------|----------|---------|-----------|
| `tahun_ajaran` | string | Yes | - | Tahun ajaran yang akan diseleksi (format: "2024/2025") |
| `kuota` | integer | No | 60 | Jumlah maksimal siswa yang diterima |

## Kriteria Seleksi

1. **Minimal Usia**: 6 tahun pada tanggal 1 Juli tahun ajaran
2. **Prioritas**: Usia lebih tua mendapat prioritas lebih tinggi
3. **Kuota**: Maksimal sesuai parameter (default: 60 siswa)

## Request Example

### cURL
```bash
curl -X POST "http://localhost:8000/api/v2/siswa/seleksi/otomatis?tahun_ajaran=2024/2025&kuota=60"
```

### Python (requests)
```python
import requests

response = requests.post(
    "http://localhost:8000/api/v2/siswa/seleksi/otomatis",
    params={
        "tahun_ajaran": "2024/2025",
        "kuota": 60
    }
)

print(response.json())
```

### JavaScript (fetch)
```javascript
const response = await fetch(
  '/api/v2/siswa/seleksi/otomatis?tahun_ajaran=2024/2025&kuota=60',
  { method: 'POST' }
);

const result = await response.json();
console.log(result);
```

## Response

### Success Response (200 OK)

```json
{
  "message": "Proses seleksi selesai",
  "tahun_ajaran": "2024/2025",
  "kuota": 60,
  "hasil": {
    "diterima": [
      {
        "nomor_pendaftaran": "PPDB202420250001",
        "nama": "Ahmad Rizki Maulana",
        "usia": 7.5
      },
      {
        "nomor_pendaftaran": "PPDB202420250002",
        "nama": "Siti Nurhaliza",
        "usia": 7.3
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

### Response Fields

| Field | Type | Deskripsi |
|-------|------|-----------|
| `message` | string | Pesan status proses |
| `tahun_ajaran` | string | Tahun ajaran yang diproses |
| `kuota` | integer | Kuota yang digunakan |
| `hasil.diterima` | array | List siswa yang diterima |
| `hasil.ditolak_usia` | array | List siswa ditolak karena usia < 6 tahun |
| `hasil.ditolak_kuota` | array | List siswa ditolak karena kuota penuh |
| `hasil.total_diterima` | integer | Total siswa diterima |
| `hasil.total_ditolak` | integer | Total siswa ditolak |

### Error Response (500 Internal Server Error)

```json
{
  "detail": "Error saat proses seleksi: [error message]"
}
```

## Proses yang Dilakukan

1. **Ambil Data Pendaftar**
   - Query semua pendaftaran dengan status `pending`
   - Filter berdasarkan `tahun_ajaran`

2. **Hitung Usia**
   - Hitung usia setiap siswa pada tanggal 1 Juli
   - Formula: `(1 Juli - tanggal_lahir) / 365.25`

3. **Filter Usia Minimum**
   - Siswa dengan usia < 6 tahun → ditolak otomatis
   - Status: `rejected`
   - Catatan: "Usia kurang dari 6 tahun (usia: X.XX tahun)"

4. **Urutkan Berdasarkan Prioritas**
   - Urutkan siswa yang memenuhi syarat berdasarkan usia (tertua ke termuda)
   - Jika usia sama, yang mendaftar lebih dulu diprioritaskan

5. **Terapkan Kuota**
   - Ambil N siswa teratas (N = kuota)
   - Status: `verified`
   - Catatan: "Diterima - Usia: X.XX tahun pada 1 Juli"

6. **Tolak Sisanya**
   - Siswa yang tidak masuk kuota → ditolak
   - Status: `rejected`
   - Catatan: "Ditolak - Kuota penuh (usia: X.XX tahun)"

7. **Update Database**
   - Commit semua perubahan status ke database
   - Set `verified_at` untuk yang diterima

## Contoh Skenario

### Skenario 1: Semua Memenuhi Syarat

**Input:**
- 50 pendaftar, semua usia ≥ 6 tahun
- Kuota: 60

**Output:**
- Diterima: 50 siswa
- Ditolak: 0 siswa

### Skenario 2: Ada yang Tidak Memenuhi Usia

**Input:**
- 70 pendaftar
  - 5 siswa usia < 6 tahun
  - 65 siswa usia ≥ 6 tahun
- Kuota: 60

**Output:**
- Diterima: 60 siswa (dari 65 yang memenuhi syarat)
- Ditolak usia: 5 siswa
- Ditolak kuota: 5 siswa

### Skenario 3: Kuota Lebih Besar dari Pendaftar

**Input:**
- 40 pendaftar, semua usia ≥ 6 tahun
- Kuota: 60

**Output:**
- Diterima: 40 siswa
- Ditolak: 0 siswa

## Catatan Penting

1. **Irreversible**: Proses ini akan mengubah status pendaftaran secara permanen
2. **Pending Only**: Hanya pendaftaran dengan status `pending` yang diproses
3. **Backup**: Disarankan backup database sebelum menjalankan
4. **Tanggal Referensi**: Selalu menggunakan 1 Juli tahun ajaran sebagai referensi
5. **Precision**: Usia dihitung dengan presisi 2 desimal

## Testing

### 1. Buat Data Test
```bash
python test_seleksi_otomatis.py create-test
```

### 2. Jalankan Seleksi
```bash
python test_seleksi_otomatis.py
```

### 3. Verifikasi Hasil
```bash
# Cek statistik
curl "http://localhost:8000/api/v2/siswa/statistics?tahun_ajaran=2024/2025"

# Cek data yang diterima
curl "http://localhost:8000/api/v2/siswa/?status=verified&tahun_ajaran=2024/2025"

# Cek data yang ditolak
curl "http://localhost:8000/api/v2/siswa/?status=rejected&tahun_ajaran=2024/2025"
```

## Related Endpoints

- `GET /api/v2/siswa/statistics` - Lihat statistik pendaftaran
- `GET /api/v2/siswa/` - List semua pendaftaran
- `GET /api/v2/siswa/{id}` - Detail pendaftaran
- `PUT /api/v2/siswa/{id}/status` - Update status manual

## Changelog

### Version 1.0.0 (2024)
- Initial release
- Kriteria: usia minimal 6 tahun, prioritas 7 tahun
- Kuota default: 60 siswa
