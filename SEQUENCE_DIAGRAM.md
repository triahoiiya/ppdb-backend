# SEQUENCE DIAGRAM - SISTEM PPDB

## 1. PENDAFTARAN SISWA BARU

```
Calon Siswa    Frontend       Backend API      Database
    |              |               |               |
    |--Akses /pendaftaran--------->|               |
    |              |--GET /jadwal/---------------->|
    |              |               |--Query jadwal-|
    |              |<--------------|-Jadwal data---|
    |              |               |               |
    |<--Tampilkan Form-------------|               |
    |              |               |               |
    |--Isi Form--->|               |               |
    |--Submit----->|               |               |
    |              |--POST /siswa/daftar---------->|
    |              |               |--Cek NIK----->|
    |              |               |<-NIK valid----|
    |              |               |--Geocoding--->|
    |              |               |<-Koordinat----|
    |              |               |--Hitung jarak-|
    |              |               |--INSERT data->|
    |              |<--------------|-Success-------|
    |<--Nomor Pendaftaran----------|               |
    |              |               |               |
```

---

## 2. VERIFIKASI DATA (ADMIN)

```
Admin       Frontend       Backend API      Database
  |             |               |               |
  |--Login----->|               |               |
  |             |--POST /auth/login------------>|
  |             |               |--Cek user---->|
  |             |<--------------|-Token---------|
  |<--Dashboard-|               |               |
  |             |               |               |
  |--Klik Data Pendaftar------->|               |
  |             |--GET /siswa/----------------->|
  |             |               |--Query list-->|
  |             |<--------------|-Data list-----|
  |<--Tampilkan List------------|               |
  |             |               |               |
  |--Klik Detail--------------->|               |
  |             |--GET /siswa/{id}------------->|
  |             |               |--Query detail>|
  |             |<--------------|-Data detail---|
  |<--Tampilkan Detail----------|               |
  |             |               |               |
  |--Klik Terima/Tolak--------->|               |
  |             |--PUT /siswa/{id}/status------>|
  |             |               |--UPDATE status|
  |             |<--------------|-Success-------|
  |<--Notifikasi----------------|               |
  |             |               |               |
```

---

## 3. CEK HASIL SELEKSI

```
Calon Siswa    Frontend       Backend API      Database
    |              |               |               |
    |--Akses /cek-hasil----------->|               |
    |<--Tampilkan Form-------------|               |
    |              |               |               |
    |--Input NIK + Tanggal Lahir->|               |
    |--Jawab Captcha-------------->|               |
    |--Submit----->|               |               |
    |              |--POST /siswa/cek-hasil------>|
    |              |               |--Query data-->|
    |              |               |<-Data siswa---|
    |              |               |--Query jadwal>|
    |              |               |<-Dokumen------|
    |              |<--------------|-Hasil---------|
    |<--Tampilkan Hasil------------|               |
    |  (Status + Dokumen)          |               |
    |              |               |               |
```

---

## 4. KELOLA JADWAL (ADMIN)

```
Admin       Frontend       Backend API      Database (db_admin)
  |             |               |               |
  |--Klik Kelola Jadwal-------->|               |
  |             |--GET /jadwal/---------------->|
  |             |               |--Query jadwal>|
  |             |<--------------|-Data jadwal---|
  |<--Tampilkan Form------------|               |
  |             |               |               |
  |--Edit Data->|               |               |
  |--Simpan---->|               |               |
  |             |--PUT /jadwal/{id}------------>|
  |             |               |--Validasi-----|
  |             |               |--UPDATE------>|
  |             |<--------------|-Success-------|
  |<--Notifikasi----------------|               |
  |             |               |               |
```

---

## 5. KELOLA KONTEN (ADMIN)

```
Admin       Frontend       Backend API      Database (db_admin)
  |             |               |               |
  |--Klik Kelola Konten-------->|               |
  |             |--GET /konten/---------------->|
  |             |               |--Query list-->|
  |             |<--------------|-Data list-----|
  |<--Tampilkan List------------|               |
  |             |               |               |
  |--Tambah/Edit--------------->|               |
  |--Upload Foto (jika ada)---->|               |
  |             |--POST/PUT /konten------------>|
  |             |               |--Save file--->|
  |             |               |--INSERT/UPDATE|
  |             |<--------------|-Success-------|
  |<--Notifikasi----------------|               |
  |             |               |               |
```

---

## 6. EXPORT DATA (ADMIN)

```
Admin       Frontend       Backend API      Database
  |             |               |               |
  |--Klik Rekap Data----------->|               |
  |             |--GET /rekap/----------------->|
  |             |               |--Query data-->|
  |             |<--------------|-Data list-----|
  |<--Tampilkan Tabel-----------|               |
  |             |               |               |
  |--Klik Export Excel--------->|               |
  |             |--GET /rekap/export----------->|
  |             |               |--Query data-->|
  |             |               |--Generate Excel|
  |             |<--------------|-File.xlsx-----|
  |<--Download File-------------|               |
  |             |               |               |
```

---

## KOMPONEN SISTEM

### Actor:
- **Calon Siswa**: User yang mendaftar dan cek hasil
- **Admin**: User yang verifikasi dan kelola sistem

### Frontend:
- React.js (SPA)
- Halaman: Beranda, Pendaftaran, Cek Hasil, Dashboard Admin

### Backend API:
- FastAPI (Python)
- Endpoints: /siswa/, /jadwal/, /konten/, /auth/, /rekap/

### Database:
- **db_ppdb**: Data siswa, pendaftaran, alamat, keluarga
- **db_admin**: Data jadwal, konten, guru, ekskul, pengumuman

---

## CATATAN

### Format Sequence Diagram:
```
Actor --> Component: Action
Component --> Database: Query
Database --> Component: Response
Component --> Actor: Result
```

### Simbol:
- `-->` : Request/Action
- `<--` : Response/Result
- `|` : Lifeline (komponen aktif)

---

**Dibuat untuk**: Sistem PPDB SDN 02 Simpang Kapuak  
**Format**: Text-based Sequence Diagram  
**Versi**: Ringkas
