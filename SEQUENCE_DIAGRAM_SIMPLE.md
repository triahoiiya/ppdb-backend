# Sequence Diagram - Fitur Baru (Sederhana)

## 1. Sequence Diagram: Kelola Tag Galeri - Tambah Tag

```
     Admin          Frontend        Backend API      Database
       |                |                |               |
       |  1. Klik       |                |               |
       | "Kelola Tag"   |                |               |
       |--------------->|                |               |
       |                |                |               |
       |  2. Tampilkan  |                |               |
       |     Modal      |                |               |
       |<---------------|                |               |
       |                |                |               |
       |  3. Isi Form   |                |               |
       | (nama, urutan) |                |               |
       |--------------->|                |               |
       |                |                |               |
       |  4. Klik       |                |               |
       |   "Tambah"     |                |               |
       |--------------->|                |               |
       |                |                |               |
       |                | 5. POST        |               |
       |                | /tag-galeri    |               |
       |                |--------------->|               |
       |                |                |               |
       |                |                | 6. Generate   |
       |                |                |    Slug       |
       |                |                |               |
       |                |                | 7. Cek        |
       |                |                |    Duplikat   |
       |                |                |-------------->|
       |                |                |               |
       |                |                | 8. Result     |
       |                |                |<--------------|
       |                |                |               |
       |                |                | 9. INSERT     |
       |                |                |    INTO       |
       |                |                |    tag_galeri |
       |                |                |-------------->|
       |                |                |               |
       |                |                | 10. Success   |
       |                |                |<--------------|
       |                |                |               |
       |                | 11. Response   |               |
       |                |    200 OK      |               |
       |                |<---------------|               |
       |                |                |               |
       | 12. Tampilkan  |                |               |
       |     Sukses     |                |               |
       |<---------------|                |               |
       |                |                |               |
       | 13. Refresh    |                |               |
       |     UI         |                |               |
       |<---------------|                |               |
```

---

## 2. Sequence Diagram: Formulir Pendaftaran - Cek Jadwal (Ditutup)

```
  Calon Siswa      Frontend        Backend API      Database
       |                |                |               |
       |  1. Akses      |                |               |
       | /pendaftaran   |                |               |
       |--------------->|                |               |
       |                |                |               |
       |                | 2. GET         |               |
       |                | /siswa/jadwal  |               |
       |                |--------------->|               |
       |                |                |               |
       |                |                | 3. Query      |
       |                |                |    Jadwal     |
       |                |                |-------------->|
       |                |                |               |
       |                |                | 4. Jadwal     |
       |                |                |    Data       |
       |                |                |<--------------|
       |                |                |               |
       |                |                | 5. Cek        |
       |                |                |    is_open    |
       |                |                |    = false    |
       |                |                |               |
       |                | 6. Response    |               |
       |                |    { is_open:  |               |
       |                |      false }   |               |
       |                |<---------------|               |
       |                |                |               |
       |  7. Tampilkan  |                |               |
       |     Pesan      |                |               |
       |   "Ditutup"    |                |               |
       |<---------------|                |               |
       |                |                |               |
       |  8. Tampilkan  |                |               |
       |     Tanggal    |                |               |
       |   Pembukaan    |                |               |
       |<---------------|                |               |
```

---

## 3. Sequence Diagram: Formulir Pendaftaran - Cek Jadwal (Dibuka)

```
  Calon Siswa      Frontend        Backend API      Database
       |                |                |               |
       |  1. Akses      |                |               |
       | /pendaftaran   |                |               |
       |--------------->|                |               |
       |                |                |               |
       |                | 2. GET         |               |
       |                | /siswa/jadwal  |               |
       |                |--------------->|               |
       |                |                |               |
       |                |                | 3. Query      |
       |                |                |    Jadwal     |
       |                |                |-------------->|
       |                |                |               |
       |                |                | 4. Jadwal     |
       |                |                |    Data       |
       |                |                |<--------------|
       |                |                |               |
       |                |                | 5. Cek        |
       |                |                |    is_open    |
       |                |                |    = true     |
       |                |                |               |
       |                | 6. Response    |               |
       |                |    { is_open:  |               |
       |                |      true }    |               |
       |                |<---------------|               |
       |                |                |               |
       |  7. Tampilkan  |                |               |
       |     Formulir   |                |               |
       |     4 Step     |                |               |
       |<---------------|                |               |
       |                |                |               |
       |  8. Isi Form   |                |               |
       |   Step 1-4     |                |               |
       |--------------->|                |               |
       |                |                |               |
       |  9. Submit     |                |               |
       |--------------->|                |               |
       |                |                |               |
       |                | 10. POST       |               |
       |                | /siswa/register|               |
       |                |--------------->|               |
       |                |                |               |
       |                |                | 11. Validasi  |
       |                |                |     Data      |
       |                |                |               |
       |                |                | 12. INSERT    |
       |                |                |     siswa,    |
       |                |                |     alamat,   |
       |                |                |     keluarga, |
       |                |                |     prestasi  |
       |                |                |-------------->|
       |                |                |               |
       |                |                | 13. Success   |
       |                |                |<--------------|
       |                |                |               |
       |                | 14. Response   |               |
       |                |     200 OK     |               |
       |                |<---------------|               |
       |                |                |               |
       | 15. Tampilkan  |                |               |
       |     Halaman    |                |               |
       |     Sukses     |                |               |
       |<---------------|                |               |
```

---

## 4. Sequence Diagram: Upload Foto dengan Tag Dinamis

```
     Admin          Frontend        Backend API      Database
       |                |                |               |
       |  1. Klik       |                |               |
       | "Upload Foto"  |                |               |
       |--------------->|                |               |
       |                |                |               |
       |                | 2. GET         |               |
       |                | /tag-galeri    |               |
       |                |--------------->|               |
       |                |                |               |
       |                |                | 3. Query Tags |
       |                |                |-------------->|
       |                |                |               |
       |                |                | 4. Tags List  |
       |                |                |<--------------|
       |                |                |               |
       |                | 5. Tags Data   |               |
       |                |<---------------|               |
       |                |                |               |
       |  6. Tampilkan  |                |               |
       |     Modal +    |                |               |
       |     Dropdown   |                |               |
       |     Tag        |                |               |
       |<---------------|                |               |
       |                |                |               |
       |  7. Pilih File |                |               |
       |     & Isi Form |                |               |
       |--------------->|                |               |
       |                |                |               |
       |  8. Submit     |                |               |
       |--------------->|                |               |
       |                |                |               |
       |                | 9. POST        |               |
       |                | /galeri        |               |
       |                |--------------->|               |
       |                |                |               |
       |                |                | 10. Save File |
       |                |                |               |
       |                |                | 11. INSERT    |
       |                |                |     galeri    |
       |                |                |-------------->|
       |                |                |               |
       |                |                | 12. Success   |
       |                |                |<--------------|
       |                |                |               |
       |                | 13. Response   |               |
       |                |     200 OK     |               |
       |                |<---------------|               |
       |                |                |               |
       | 14. Tampilkan  |                |               |
       |     Sukses     |                |               |
       |<---------------|                |               |
```
