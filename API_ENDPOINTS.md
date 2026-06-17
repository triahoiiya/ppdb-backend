# API Endpoints Documentation

Base URL: `http://localhost:8000/api`

## Authentication

### Login
```http
POST /auth/login
Content-Type: application/json

{
  "username": "admin",
  "password": "admin123"
}

Response:
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@ppdb.com",
    "role": "admin"
  }
}
```

### Get Current User
```http
GET /auth/me?username=admin
Authorization: Bearer {token}

Response:
{
  "id": 1,
  "username": "admin",
  "email": "admin@ppdb.com",
  "role": "admin"
}
```

---

## Siswa (Students)

### Get All Siswa (with pagination & filters)
```http
GET /siswa?page=1&per_page=10&status=pending&search=ahmad

Query Parameters:
- page: int (default: 1)
- per_page: int (default: 10, max: 100)
- status: string (optional: pending, verified, rejected)
- search: string (optional: search by name or NISN)

Response:
{
  "total": 142,
  "page": 1,
  "per_page": 10,
  "data": [
    {
      "id": 1,
      "nisn": "0091234567",
      "nama_lengkap": "Ahmad Fauzi",
      "jenis_kelamin": "L",
      "tempat_lahir": "Jakarta",
      "tanggal_lahir": "2008-05-15",
      "alamat": "Jl. Merdeka No. 123",
      "no_telepon": "081234567890",
      "email": "ahmad@example.com",
      "nama_ayah": "Budi Santoso",
      "nama_ibu": "Siti Rahayu",
      "pekerjaan_ayah": "Wiraswasta",
      "pekerjaan_ibu": "Ibu Rumah Tangga",
      "no_telepon_ortu": "081234567891",
      "asal_sekolah": "SMP Negeri 1",
      "alamat_sekolah": "Jl. Pendidikan No. 1",
      "status": "pending",
      "catatan": null,
      "tanggal_daftar": "2024-04-08T10:30:00",
      "tanggal_verifikasi": null
    }
  ]
}
```

### Get Statistics
```http
GET /siswa/statistics

Response:
{
  "total": 142,
  "verified": 98,
  "pending": 32,
  "rejected": 12
}
```

### Get Siswa by ID
```http
GET /siswa/{siswa_id}

Response:
{
  "id": 1,
  "nisn": "0091234567",
  "nama_lengkap": "Ahmad Fauzi",
  ...
}
```

### Create Siswa (Pendaftaran)
```http
POST /siswa
Content-Type: application/json

{
  "nisn": "0091234567",
  "nama_lengkap": "Ahmad Fauzi",
  "jenis_kelamin": "L",
  "tempat_lahir": "Jakarta",
  "tanggal_lahir": "2008-05-15",
  "alamat": "Jl. Merdeka No. 123",
  "no_telepon": "081234567890",
  "email": "ahmad@example.com",
  "nama_ayah": "Budi Santoso",
  "nama_ibu": "Siti Rahayu",
  "pekerjaan_ayah": "Wiraswasta",
  "pekerjaan_ibu": "Ibu Rumah Tangga",
  "no_telepon_ortu": "081234567891",
  "asal_sekolah": "SMP Negeri 1",
  "alamat_sekolah": "Jl. Pendidikan No. 1"
}

Response: 201 Created
{
  "id": 1,
  "nisn": "0091234567",
  "status": "pending",
  ...
}
```

### Update Siswa
```http
PUT /siswa/{siswa_id}
Content-Type: application/json

{
  "nama_lengkap": "Ahmad Fauzi Updated",
  "no_telepon": "081234567899"
}

Response:
{
  "id": 1,
  "nama_lengkap": "Ahmad Fauzi Updated",
  ...
}
```

### Delete Siswa
```http
DELETE /siswa/{siswa_id}

Response:
{
  "message": "Siswa berhasil dihapus"
}
```

### Verify Siswa (Approve)
```http
PATCH /siswa/{siswa_id}/verify
Content-Type: application/json

{
  "catatan": "Data lengkap dan valid"
}

Response:
{
  "message": "Siswa berhasil diverifikasi",
  "data": {
    "id": 1,
    "status": "verified",
    "tanggal_verifikasi": "2024-04-08T11:00:00",
    ...
  }
}
```

### Reject Siswa
```http
PATCH /siswa/{siswa_id}/reject
Content-Type: application/json

{
  "catatan": "Data tidak lengkap"
}

Response:
{
  "message": "Siswa ditolak",
  "data": {
    "id": 1,
    "status": "rejected",
    ...
  }
}
```

---

## Testing

### Using Swagger UI
Open: `http://localhost:8000/docs`

### Using curl

**Login:**
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

**Get Siswa:**
```bash
curl http://localhost:8000/api/siswa?page=1&per_page=10
```

**Get Statistics:**
```bash
curl http://localhost:8000/api/siswa/statistics
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "NISN sudah terdaftar"
}
```

### 401 Unauthorized
```json
{
  "detail": "Username atau password salah"
}
```

### 404 Not Found
```json
{
  "detail": "Siswa tidak ditemukan"
}
```

### 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```
