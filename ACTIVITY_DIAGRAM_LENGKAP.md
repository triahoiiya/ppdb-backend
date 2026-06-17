# ACTIVITY DIAGRAM - SISTEM PPDB
## Dokumentasi Alur Proses Lengkap

---

## 1. PROSES PENDAFTARAN SISWA BARU

```
[START]
   |
   v
Calon Siswa mengakses halaman Beranda
   |
   v
Klik tombol "Daftar Sekarang"
   |
   v
Sistem cek jadwal PPDB di database
   |
   v
<Apakah jadwal aktif?>
   |
   +--[TIDAK]--> Tampilkan pesan "Pendaftaran belum/sudah ditutup"
   |                |
   |                v
   |             [END]
   |
   +--[YA]-----> Tampilkan Form Pendaftaran
                    |
                    v
                 Calon Siswa mengisi form:
                 - Data Siswa (NIK, Nama, TTL, dll)
                 - Data Alamat
                 - Data Keluarga (Ayah, Ibu, Wali)
                 - Data Prestasi (opsional)
                    |
                    v
                 Klik tombol "Daftar"
                    |
                    v
                 Sistem validasi data:
                 - NIK harus 16 digit
                 - Semua field wajib terisi
                    |
                    v
                 <Validasi berhasil?>
                    |
                    +--[TIDAK]--> Tampilkan pesan error
                    |                |
                    |                v
                    |             Kembali ke form
                    |
                    +--[YA]-----> Sistem cek NIK di database
                                     |
                                     v
                                  <NIK sudah terdaftar?>
                                     |
                                     +--[YA]-----> Tampilkan error:
                                     |             "NIK sudah terdaftar"
                                     |                |
                                     |                v
                                     |             [END]
                                     |
                                     +--[TIDAK]--> Sistem hitung jarak ke sekolah
                                                      (menggunakan geocoding)
                                                      |
                                                      v
                                                   Sistem simpan data ke database:
                                                   - Tabel siswa
                                                   - Tabel pendaftaran
                                                   - Tabel alamat
                                                   - Tabel keluarga
                                                   - Tabel prestasi
                                                      |
                                                      v
                                                   Generate Nomor Pendaftaran
                                                   (Format: PPDB{tahun}{id})
                                                      |
                                                      v
                                                   Tampilkan halaman sukses dengan:
                                                   - Nomor Pendaftaran
                                                   - Nama Siswa
                                                   - Status: Pending
                                                      |
                                                      v
                                                   [END]
```

---

## 2. PROSES VERIFIKASI DATA (ADMIN)

```
[START]
   |
   v
Admin login ke sistem
   |
   v
<Login berhasil?>
   |
   +--[TIDAK]--> Tampilkan error "Username/Password salah"
   |                |
   |                v
   |             [END]
   |
   +--[YA]-----> Masuk ke Dashboard Admin
                    |
                    v
                 Klik menu "Data Pendaftar"
                    |
                    v
                 Sistem tampilkan daftar pendaftar dengan filter:
                 - Semua
                 - Pending
                 - Verified (Diterima)
                 - Rejected (Ditolak)
                    |
                    v
                 Admin pilih filter status
                    |
                    v
                 Sistem tampilkan data sesuai filter
                    |
                    v
                 Admin klik "Lihat Detail" pada salah satu pendaftar
                    |
                    v
                 Sistem tampilkan detail lengkap:
                 - Data Siswa
                 - Data Alamat (dengan jarak ke sekolah)
                 - Data Keluarga
                 - Data Prestasi
                    |
                    v
                 Admin review data
                    |
                    v
                 <Data valid?>
                    |
                    +--[TIDAK]--> Admin klik "Tolak"
                    |                |
                    |                v
                    |             Admin input alasan penolakan
                    |                |
                    |                v
                    |             Sistem update status = "rejected"
                    |             Sistem simpan catatan penolakan
                    |                |
                    |                v
                    |             Tampilkan notifikasi sukses
                    |                |
                    |                v
                    |             Kembali ke daftar pendaftar
                    |
                    +--[YA]-----> Admin klik "Terima"
                                     |
                                     v
                                  Sistem update status = "verified"
                                  Sistem simpan tanggal verifikasi
                                     |
                                     v
                                  Tampilkan notifikasi sukses
                                     |
                                     v
                                  Kembali ke daftar pendaftar
                                     |
                                     v
                                  <Masih ada data pending?>
                                     |
                                     +--[YA]-----> Ulangi proses verifikasi
                                     |
                                     +--[TIDAK]--> Admin logout
                                                      |
                                                      v
                                                   [END]
```

---

## 3. CEK HASIL SELEKSI (CALON SISWA)

```
[START]
   |
   v
Calon Siswa akses halaman "Cek Hasil"
   |
   v
Sistem tampilkan form dengan 2 kolom:
- Kolom Kiri: Form Input
- Kolom Kanan: Placeholder "Belum Ada Hasil"
   |
   v
Calon Siswa input:
- NIK (16 digit)
- Tanggal Lahir
   |
   v
Sistem generate Captcha (soal matematika)
   |
   v
Calon Siswa jawab Captcha
   |
   v
Klik tombol "Cek Hasil Seleksi"
   |
   v
Sistem validasi input:
- NIK harus 16 digit
- Tanggal lahir harus diisi
- Captcha harus dijawab
   |
   v
<Validasi berhasil?>
   |
   +--[TIDAK]--> Tampilkan pesan error
   |                |
   |                v
   |             <Captcha salah?>
   |                |
   |                +--[YA]-----> Increment counter percobaan
   |                |                |
   |                |                v
   |                |             <Percobaan >= 3?>
   |                |                |
   |                |                +--[YA]-----> Blokir akses 30 detik
   |                |                |                |
   |                |                |                v
   |                |                |             Tampilkan countdown timer
   |                |                |                |
   |                |                |                v
   |                |                |             [END]
   |                |                |
   |                |                +--[TIDAK]--> Generate captcha baru
   |                |                                 |
   |                |                                 v
   |                |                              Kembali ke form
   |                |
   |                +--[TIDAK]---> Kembali ke form
   |
   +--[YA]-----> Sistem cari data di database berdasarkan:
                    - NIK
                    - Tanggal Lahir
                    - Tahun Ajaran aktif
                    |
                    v
                 <Data ditemukan?>
                    |
                    +--[TIDAK]--> Increment counter percobaan
                    |                |
                    |                v
                    |             <Percobaan >= 5?>
                    |                |
                    |                +--[YA]-----> Blokir akses 60 detik
                    |                |                |
                    |                |                v
                    |                |             Tampilkan countdown timer
                    |                |                |
                    |                |                v
                    |                |             [END]
                    |                |
                    |                +--[TIDAK]--> Tampilkan error:
                    |                              "Data tidak ditemukan"
                    |                                 |
                    |                                 v
                    |                              Generate captcha baru
                    |                                 |
                    |                                 v
                    |                              Kembali ke form
                    |
                    +--[YA]-----> Sistem ambil data hasil seleksi
                                     |
                                     v
                                  Sistem ambil jadwal PPDB
                                  (untuk dokumen daftar ulang)
                                     |
                                     v
                                  Tampilkan hasil di kolom kanan:
                                     |
                                     v
                                  <Status = "verified"?>
                                     |
                                     +--[YA]-----> Tampilkan:
                                     |             - Badge "DITERIMA" (hijau)
                                     |             - Pesan selamat
                                     |             - Detail Pendaftaran (landscape)
                                     |             - Dokumen yang Perlu Dibawa
                                     |                |
                                     |                v
                                     |             [END]
                                     |
                                     +--[TIDAK]---> <Status = "rejected"?>
                                                       |
                                                       +--[YA]-----> Tampilkan:
                                                       |             - Badge "DITOLAK" (merah)
                                                       |             - Pesan penolakan
                                                       |             - Detail Pendaftaran
                                                       |             - Alasan penolakan
                                                       |                |
                                                       |                v
                                                       |             [END]
                                                       |
                                                       +--[TIDAK]---> Tampilkan:
                                                                     - Badge "MENUNGGU" (kuning)
                                                                     - Pesan "Dalam proses verifikasi"
                                                                     - Detail Pendaftaran
                                                                        |
                                                                        v
                                                                     [END]
```

---

## 4. KELOLA JADWAL PPDB (ADMIN) - Database: db_admin

```
[START]
   |
   v
Admin login → Dashboard
   |
   v
Klik "Kelola Jadwal"
   |
   v
<Jadwal sudah ada?>
   |
   +--[YA]-----> Tampilkan form EDIT dengan data existing
   |                |
   |                v
   |             Admin edit data
   |                |
   |                v
   |             Klik "Simpan"
   |                |
   |                v
   |             Validasi input
   |                |
   |                v
   |             <Valid?>
   |                |
   |                +--[TIDAK]--> Tampilkan error → Kembali ke form
   |                |
   |                +--[YA]-----> UPDATE jadwal_ppdb
   |                                 |
   |                                 v
   |                              Notifikasi "Berhasil diperbarui"
   |                                 |
   |                                 v
   |                              [END]
   |
   +--[TIDAK]---> Tampilkan form TAMBAH BARU (kosong)
                     |
                     v
                  Admin input:
                  • Tahun Ajaran (2024/2025)
                  • Tanggal Mulai Pendaftaran
                  • Tanggal Selesai Pendaftaran
                  • Tanggal Hasil Seleksi Buka
                  • Tanggal Hasil Seleksi Tutup
                  • Dokumen (satu per baris)
                     |
                     v
                  Klik "Simpan"
                     |
                     v
                  Validasi input
                     |
                     v
                  <Valid?>
                     |
                     +--[TIDAK]--> Tampilkan error → Kembali ke form
                     |
                     +--[YA]-----> INSERT INTO jadwal_ppdb
                                      |
                                      v
                                   Notifikasi "Berhasil disimpan"
                                      |
                                      v
                                   [END]
```

### LOGIKA OTOMATIS:

**1. Status Pendaftaran (Otomatis):**
```
IF NOW() < tanggal_mulai → Status: "Belum Buka"
IF tanggal_mulai <= NOW() <= tanggal_selesai → Status: "Buka" (Form aktif)
IF NOW() > tanggal_selesai → Status: "Tutup" (Form disabled)
```

**2. Status Cek Hasil (Otomatis):**
```
IF NOW() < tanggal_hasil_buka → Status: "Belum Buka"
IF tanggal_hasil_buka <= NOW() <= tanggal_hasil_tutup → Status: "Buka"
IF NOW() > tanggal_hasil_tutup → Status: "Tutup"
```

**3. Database:**
- Tabel: `db_admin.jadwal_ppdb`
- Field penting: tahun_ajaran, tanggal_mulai, tanggal_selesai, tanggal_hasil_buka, tanggal_hasil_tutup, dokumen_daftar_ulang

---

## 5. KELOLA DATA GURU (ADMIN) - Database: db_admin

```
[START]
   |
   v
Admin login → Dashboard
   |
   v
Klik "Kelola Guru"
   |
   v
Sistem tampilkan daftar guru dari database
   |
   v
<Aksi yang dipilih?>
   |
   +--[TAMBAH]-----> Klik tombol "Tambah Guru"
   |                    |
   |                    v
   |                 Tampilkan form kosong:
   |                 • Nama
   |                 • NIP
   |                 • Jabatan
   |                 • Foto (upload)
   |                    |
   |                    v
   |                 Admin input data
   |                    |
   |                    v
   |                 <Ada foto?>
   |                    |
   |                    +--[YA]-----> Upload foto ke server
   |                    |                |
   |                    |                v
   |                    |             Validasi foto (JPG/PNG, max 5MB)
   |                    |                |
   |                    |                v
   |                    |             <Valid?>
   |                    |                |
   |                    |                +--[TIDAK]--> Error → Kembali
   |                    |                |
   |                    |                +--[YA]-----> Simpan foto
   |                    |
   |                    +--[TIDAK]---> Lanjut tanpa foto
   |                                      |
   |                                      v
   |                                   Klik "Simpan"
   |                                      |
   |                                      v
   |                                   Validasi input
   |                                      |
   |                                      v
   |                                   <Valid?>
   |                                      |
   |                                      +--[TIDAK]--> Error → Kembali
   |                                      |
   |                                      +--[YA]-----> INSERT INTO guru
   |                                                       |
   |                                                       v
   |                                                    Notifikasi "Berhasil"
   |                                                       |
   |                                                       v
   |                                                    Refresh daftar
   |                                                       |
   |                                                       v
   |                                                    [END]
   |
   +--[EDIT]-------> Klik tombol "Edit" pada guru
   |                    |
   |                    v
   |                 Tampilkan form dengan data existing
   |                    |
   |                    v
   |                 Admin edit data
   |                    |
   |                    v
   |                 <Ganti foto?>
   |                    |
   |                    +--[YA]-----> Upload foto baru
   |                    |                |
   |                    |                v
   |                    |             Hapus foto lama
   |                    |                |
   |                    |                v
   |                    |             Simpan foto baru
   |                    |
   |                    +--[TIDAK]---> Tetap pakai foto lama
   |                                      |
   |                                      v
   |                                   Klik "Simpan"
   |                                      |
   |                                      v
   |                                   UPDATE guru
   |                                      |
   |                                      v
   |                                   Notifikasi "Berhasil"
   |                                      |
   |                                      v
   |                                   Refresh daftar
   |                                      |
   |                                      v
   |                                   [END]
   |
   +--[HAPUS]------> Klik tombol "Hapus" pada guru
                        |
                        v
                     Tampilkan konfirmasi:
                     "Yakin hapus data guru ini?"
                        |
                        v
                     <Konfirmasi?>
                        |
                        +--[TIDAK]--> Batal → Kembali ke daftar
                        |
                        +--[YA]-----> Hapus foto dari server (jika ada)
                                         |
                                         v
                                      DELETE FROM guru WHERE id = {id}
                                         |
                                         v
                                      Notifikasi "Berhasil dihapus"
                                         |
                                         v
                                      Refresh daftar
                                         |
                                         v
                                      [END]
```

### DATABASE:
- **Tabel**: `db_admin.guru`
- **Field**: id, nama, nip, jabatan, foto_url, is_active, created_at, updated_at

### VALIDASI:
- Nama wajib diisi
- Foto: JPG/PNG, max 5MB
- Foto disimpan di: `/uploads/guru/`

---

## 6. KELOLA KONTEN WEBSITE (ADMIN)

```
[START]
   |
   v
Admin login ke sistem
   |
   v
Masuk ke Dashboard
   |
   v
Admin pilih menu konten:
- Kelola Pengumuman
- Kelola Konten (Profil, Visi Misi, dll)
- Kelola Guru
- Kelola Ekstrakurikuler
- Kelola Galeri/Fasilitas
   |
   v
<Menu yang dipilih?>
   |
   +--[Pengumuman]-----> Tampilkan daftar pengumuman
   |                        |
   |                        v
   |                     Admin klik "Tambah Pengumuman"
   |                        |
   |                        v
   |                     Input: Judul, Isi, Tanggal
   |                        |
   |                        v
   |                     Klik "Simpan"
   |                        |
   |                        v
   |                     Sistem simpan ke database
   |                        |
   |                        v
   |                     [END]
   |
   +--[Konten]---------> Tampilkan daftar konten
   |                        |
   |                        v
   |                     Admin klik "Edit" atau "Tambah"
   |                        |
   |                        v
   |                     Input: Judul, Konten, Kategori
   |                        |
   |                        v
   |                     Klik "Simpan"
   |                        |
   |                        v
   |                     Sistem simpan ke database
   |                        |
   |                        v
   |                     [END]
   |
   +--[Guru]-----------> Tampilkan daftar guru
   |                        |
   |                        v
   |                     Admin klik "Tambah Guru"
   |                        |
   |                        v
   |                     Input: Nama, NIP, Jabatan, Foto
   |                        |
   |                        v
   |                     <Ada foto?>
   |                        |
   |                        +--[YA]-----> Upload foto ke server
   |                        |                |
   |                        |                v
   |                        |             Sistem simpan path foto
   |                        |
   |                        +--[TIDAK]---> Lanjut tanpa foto
   |                                          |
   |                                          v
   |                                       Klik "Simpan"
   |                                          |
   |                                          v
   |                                       Sistem simpan ke database
   |                                          |
   |                                          v
   |                                       [END]
   |
   +--[Ekstrakurikuler]-> Tampilkan daftar ekskul
   |                        |
   |                        v
   |                     Admin klik "Tambah Ekskul"
   |                        |
   |                        v
   |                     Input: Nama, Deskripsi, Jadwal, Foto
   |                        |
   |                        v
   |                     Upload foto
   |                        |
   |                        v
   |                     Klik "Simpan"
   |                        |
   |                        v
   |                     Sistem simpan ke database
   |                        |
   |                        v
   |                     [END]
   |
   +--[Galeri]---------> Tampilkan daftar foto galeri
                            |
                            v
                         Admin klik "Tambah Foto"
                            |
                            v
                         Input: Judul, Deskripsi, Kategori
                            |
                            v
                         Upload foto
                            |
                            v
                         Sistem validasi:
                         - Format: JPG, PNG
                         - Ukuran max: 5MB
                            |
                            v
                         <Validasi berhasil?>
                            |
                            +--[TIDAK]--> Tampilkan error
                            |                |
                            |                v
                            |             Kembali ke form
                            |
                            +--[YA]-----> Sistem upload foto
                                             |
                                             v
                                          Sistem simpan data ke database
                                             |
                                             v
                                          Tampilkan notifikasi sukses
                                             |
                                             v
                                          [END]
```

---

## 6. REKAP & EXPORT DATA (ADMIN)

```
[START]
   |
   v
Admin login ke sistem
   |
   v
Masuk ke Dashboard
   |
   v
Klik menu "Rekap Data"
   |
   v
Sistem tampilkan statistik:
- Total Pendaftar
- Jumlah Pending
- Jumlah Diterima
- Jumlah Ditolak
   |
   v
Sistem tampilkan filter:
- Tahun Ajaran
- Status
- Tanggal Daftar
   |
   v
Admin pilih filter yang diinginkan
   |
   v
Klik "Tampilkan Data"
   |
   v
Sistem query database sesuai filter
   |
   v
Tampilkan tabel data pendaftar
   |
   v
<Admin ingin export?>
   |
   +--[TIDAK]--> Admin review data di tabel
   |                |
   |                v
   |             [END]
   |
   +--[YA]-----> Admin klik "Export ke Excel"
                    |
                    v
                 Sistem generate file Excel dengan data:
                 - Nomor Pendaftaran
                 - Nama Lengkap
                 - NIK
                 - Jenis Kelamin
                 - Tempat, Tanggal Lahir
                 - Alamat Lengkap
                 - Data Orang Tua
                 - Status
                 - Tanggal Daftar
                    |
                    v
                 Sistem download file ke komputer admin
                    |
                    v
                 Tampilkan notifikasi "Export berhasil"
                    |
                    v
                 [END]
```

---

## 7. SISTEM KEAMANAN & VALIDASI

### A. Validasi NIK Unik

```
[Saat Pendaftaran]
   |
   v
Sistem terima input NIK
   |
   v
Query database: SELECT * FROM siswa WHERE nik = {input_nik}
   |
   v
<NIK ditemukan?>
   |
   +--[YA]-----> Cek tahun ajaran pendaftaran
   |                |
   |                v
   |             <NIK terdaftar di tahun ajaran yang sama?>
   |                |
   |                +--[YA]-----> Return error:
   |                |             "NIK sudah terdaftar untuk tahun ajaran ini
   |                |              dengan nomor pendaftaran {nomor}"
   |                |                |
   |                |                v
   |                |             [STOP - Pendaftaran ditolak]
   |                |
   |                +--[TIDAK]---> Return error:
   |                              "NIK sudah terdaftar atas nama {nama}.
   |                               Satu NIK hanya dapat digunakan untuk
   |                               satu pendaftaran."
   |                                 |
   |                                 v
   |                              [STOP - Pendaftaran ditolak]
   |
   +--[TIDAK]---> Lanjutkan proses pendaftaran
                     |
                     v
                  [CONTINUE]
```

### B. Sistem Captcha & Rate Limiting

```
[Saat Cek Hasil]
   |
   v
Sistem generate captcha (soal matematika)
   |
   v
User input jawaban
   |
   v
<Jawaban benar?>
   |
   +--[YA]-----> Reset counter percobaan
   |                |
   |                v
   |             Lanjutkan ke query database
   |                |
   |                v
   |             [CONTINUE]
   |
   +--[TIDAK]---> Increment counter percobaan captcha
                     |
                     v
                  <Counter captcha >= 3?>
                     |
                     +--[YA]-----> Blokir akses selama 30 detik
                     |                |
                     |                v
                     |             Start countdown timer
                     |                |
                     |                v
                     |             Disable semua input
                     |                |
                     |                v
                     |             <Timer habis?>
                     |                |
                     |                +--[YA]-----> Reset counter
                     |                |                |
                     |                |                v
                     |                |             Enable input
                     |                |                |
                     |                |                v
                     |                |             Generate captcha baru
                     |                |                |
                     |                |                v
                     |                |             [CONTINUE]
                     |                |
                     |                +--[TIDAK]---> Tunggu...
                     |
                     +--[TIDAK]---> Tampilkan error:
                                   "Jawaban salah. Sisa percobaan: {3-counter}"
                                      |
                                      v
                                   Generate captcha baru
                                      |
                                      v
                                   [RETRY]
```

### C. Validasi Jadwal PPDB

```
[Saat Akses Form Pendaftaran]
   |
   v
Sistem query jadwal: SELECT * FROM jadwal_ppdb WHERE status = 'active'
   |
   v
<Jadwal ditemukan?>
   |
   +--[TIDAK]---> Return error:
   |              "Jadwal pendaftaran belum tersedia"
   |                 |
   |                 v
   |              [STOP - Akses ditolak]
   |
   +--[YA]-----> Ambil tanggal_mulai dan tanggal_selesai
                    |
                    v
                 Ambil waktu sekarang (current_time)
                    |
                    v
                 <current_time < tanggal_mulai?>
                    |
                    +--[YA]-----> Return error:
                    |             "Pendaftaran akan dibuka pada {tanggal_mulai}"
                    |                |
                    |                v
                    |             [STOP - Akses ditolak]
                    |
                    +--[TIDAK]---> <current_time > tanggal_selesai?>
                                      |
                                      +--[YA]-----> Return error:
                                      |             "Pendaftaran telah ditutup"
                                      |                |
                                      |                v
                                      |             [STOP - Akses ditolak]
                                      |
                                      +--[TIDAK]---> Return success:
                                                    "Pendaftaran dibuka sampai {tanggal_selesai}"
                                                       |
                                                       v
                                                    [CONTINUE - Tampilkan form]
```

---

## CATATAN PENTING

### Simbol yang Digunakan:
- `[START]` / `[END]` = Titik awal/akhir proses
- `<Kondisi?>` = Decision point (percabangan)
- `+--[YA]-->` / `+--[TIDAK]-->` = Jalur keputusan
- `|` dan `v` = Alur proses
- `[STOP]` = Proses dihentikan
- `[CONTINUE]` = Proses dilanjutkan
- `[RETRY]` = Ulangi proses

### Fitur Keamanan:
1. **NIK Unik**: Satu NIK hanya bisa digunakan untuk satu pendaftaran
2. **Captcha**: Mencegah bot/spam dengan soal matematika
3. **Rate Limiting**: Blokir sementara setelah percobaan gagal berlebihan
4. **Validasi Jadwal**: Cek otomatis apakah pendaftaran sedang dibuka
5. **Session Management**: Admin harus login untuk akses dashboard

### Database Tables:
- `siswa` - Data master siswa
- `pendaftaran` - Data proses PPDB
- `alamat` - Alamat lengkap dengan koordinat
- `keluarga` - Data orang tua/wali
- `prestasi` - Prestasi siswa
- `jadwal_ppdb` - Jadwal pendaftaran (di db_admin)
- `users` - Data admin
- `konten` - Konten website
- `pengumuman` - Pengumuman sekolah
- `guru` - Data guru
- `ekstrakurikuler` - Data ekskul
- `galeri` - Foto galeri/fasilitas

### API Endpoints:
- `POST /api/siswa/daftar` - Pendaftaran baru
- `POST /api/siswa/cek-hasil` - Cek hasil seleksi
- `GET /api/siswa/` - List pendaftar (admin)
- `GET /api/siswa/{id}` - Detail pendaftar (admin)
- `PUT /api/siswa/{id}/status` - Update status (admin)
- `GET /api/jadwal/` - Get jadwal PPDB
- `POST /api/jadwal/` - Create jadwal (admin)
- `PUT /api/jadwal/{id}` - Update jadwal (admin)
- `POST /api/auth/login` - Login admin
- `GET /api/rekap/` - Rekap data (admin)

---

**Dibuat untuk**: Sistem PPDB SD  
**Versi**: 2.0  
**Tanggal**: 2026  
**Format**: Activity Diagram (Text-based)
