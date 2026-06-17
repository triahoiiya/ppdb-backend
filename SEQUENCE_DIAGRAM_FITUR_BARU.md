# Sequence Diagram - Fitur Baru

## 1. Sequence Diagram: Kelola Tag Galeri - Tambah Tag

```mermaid
sequenceDiagram
    actor Admin
    participant UI as KelolaGaleri.jsx
    participant API as api.js
    participant Backend as konten/routes.py
    participant Model as TagGaleri Model
    participant DB as Database (db_admin)

    Admin->>UI: Klik "Kelola Tag"
    UI->>UI: setShowTagModal(true)
    UI->>UI: Tampilkan Modal
    
    Admin->>UI: Isi Form (nama, urutan)
    Admin->>UI: Klik "Tambah"
    
    UI->>UI: Validasi Input
    alt Input Invalid
        UI->>Admin: Tampilkan Error
    else Input Valid
        UI->>UI: setSaving(true)
        UI->>API: createTagGaleri(formData)
        
        API->>Backend: POST /api/konten/tag-galeri
        Note over API,Backend: Content-Type: multipart/form-data<br/>Body: { nama, urutan }
        
        Backend->>Backend: Generate Slug
        Note over Backend: slug = re.sub(r'[^a-z0-9]+', '-', nama.lower())
        
        Backend->>Model: Query: Check Duplicate Slug
        Model->>DB: SELECT * FROM tag_galeri WHERE slug = ?
        DB-->>Model: Result
        Model-->>Backend: Slug Status
        
        alt Slug Exists
            Backend-->>API: 400 Bad Request
            Note over Backend,API: { detail: "Tag dengan nama serupa sudah ada" }
            API-->>UI: Error Response
            UI->>UI: setSaving(false)
            UI->>Admin: Alert Error
        else Slug Unique
            Backend->>Model: Create TagGaleri Object
            Model->>DB: INSERT INTO tag_galeri (nama, slug, urutan)
            DB-->>Model: Success (id)
            Model-->>Backend: Tag Object
            
            Backend-->>API: 200 OK
            Note over Backend,API: { message: "Tag berhasil ditambahkan",<br/>data: { id, nama, slug } }
            
            API-->>UI: Success Response
            UI->>UI: setSaving(false)
            UI->>UI: setShowTagModal(false)
            UI->>UI: fetchData() - Refresh
            
            UI->>API: getTagGaleri()
            API->>Backend: GET /api/konten/tag-galeri
            Backend->>Model: Query All Active Tags
            Model->>DB: SELECT * FROM tag_galeri WHERE is_active = 1
            DB-->>Model: Tags List
            Model-->>Backend: Tags Array
            Backend-->>API: 200 OK { data: [...] }
            API-->>UI: Tags Data
            
            UI->>UI: Update State (tags)
            UI->>UI: Update Filter Buttons
            UI->>UI: Update Dropdown Kategori
            UI->>Admin: Tampilkan Sukses
        end
    end
```

---

## 2. Sequence Diagram: Kelola Tag Galeri - Edit Tag

```mermaid
sequenceDiagram
    actor Admin
    participant UI as KelolaGaleri.jsx
    participant API as api.js
    participant Backend as konten/routes.py
    participant Model as TagGaleri Model
    participant DB as Database (db_admin)

    Admin->>UI: Klik "Edit" pada Tag
    UI->>UI: handleEditTag(tag)
    UI->>UI: setEditingTag(tag)
    UI->>UI: setTagForm({ nama, urutan })
    UI->>UI: setShowTagModal(true)
    
    Admin->>UI: Edit Nama/Urutan
    Admin->>UI: Klik "Update"
    
    UI->>UI: Validasi Input
    alt Input Invalid
        UI->>Admin: Tampilkan Error
    else Input Valid
        UI->>UI: setSaving(true)
        UI->>API: updateTagGaleri(tag.id, formData)
        
        API->>Backend: PUT /api/konten/tag-galeri/:id
        Note over API,Backend: Body: { nama, urutan }
        
        Backend->>Model: Query: Find Tag by ID
        Model->>DB: SELECT * FROM tag_galeri WHERE id = ?
        DB-->>Model: Tag Object
        Model-->>Backend: Tag Found
        
        alt Tag Not Found
            Backend-->>API: 404 Not Found
            API-->>UI: Error Response
            UI->>Admin: Alert "Tag tidak ditemukan"
        else Tag Found
            Backend->>Backend: Generate New Slug
            
            Backend->>Model: Check Duplicate (exclude self)
            Model->>DB: SELECT * FROM tag_galeri<br/>WHERE slug = ? AND id != ?
            DB-->>Model: Result
            Model-->>Backend: Slug Status
            
            alt Slug Exists
                Backend-->>API: 400 Bad Request
                API-->>UI: Error Response
                UI->>Admin: Alert "Tag sudah ada"
            else Slug Unique
                Backend->>Model: Update Tag
                Model->>DB: UPDATE tag_galeri<br/>SET nama = ?, slug = ?, urutan = ?<br/>WHERE id = ?
                DB-->>Model: Success
                Model-->>Backend: Updated Tag
                
                Backend-->>API: 200 OK
                Note over Backend,API: { message: "Tag berhasil diupdate",<br/>data: { id, nama, slug } }
                
                API-->>UI: Success Response
                UI->>UI: setSaving(false)
                UI->>UI: setEditingTag(null)
                UI->>UI: setShowTagModal(false)
                UI->>UI: fetchData() - Refresh
                UI->>Admin: Tampilkan Sukses
            end
        end
    end
```

---

## 3. Sequence Diagram: Kelola Tag Galeri - Hapus Tag

```mermaid
sequenceDiagram
    actor Admin
    participant UI as KelolaGaleri.jsx
    participant API as api.js
    participant Backend as konten/routes.py
    participant Model as TagGaleri Model
    participant DB as Database (db_admin)

    Admin->>UI: Klik "Hapus" pada Tag
    UI->>Admin: Konfirmasi: "Hapus tag ini?"
    
    alt Admin Klik "Batal"
        Admin->>UI: Batal
        UI->>Admin: Tidak ada aksi
    else Admin Klik "Ya"
        Admin->>UI: Konfirmasi Hapus
        UI->>API: deleteTagGaleri(tag.id)
        
        API->>Backend: DELETE /api/konten/tag-galeri/:id
        
        Backend->>Model: Query: Find Tag by ID
        Model->>DB: SELECT * FROM tag_galeri WHERE id = ?
        DB-->>Model: Tag Object
        Model-->>Backend: Tag Found
        
        alt Tag Not Found
            Backend-->>API: 404 Not Found
            API-->>UI: Error Response
            UI->>Admin: Alert "Tag tidak ditemukan"
        else Tag Found
            Backend->>Model: Delete Tag
            Model->>DB: DELETE FROM tag_galeri WHERE id = ?
            DB-->>Model: Success
            Model-->>Backend: Deleted
            
            Backend-->>API: 200 OK
            Note over Backend,API: { message: "Tag berhasil dihapus" }
            
            API-->>UI: Success Response
            UI->>UI: fetchData() - Refresh
            
            UI->>API: getTagGaleri()
            API->>Backend: GET /api/konten/tag-galeri
            Backend->>Model: Query All Tags
            Model->>DB: SELECT * FROM tag_galeri
            DB-->>Model: Tags List
            Model-->>Backend: Tags Array
            Backend-->>API: 200 OK
            API-->>UI: Tags Data
            
            UI->>UI: Update State
            UI->>UI: Remove Tag dari Filter
            UI->>UI: Remove Tag dari Dropdown
            UI->>Admin: Tampilkan Sukses
            
            Note over UI,Admin: Foto dengan tag ini tidak terhapus,<br/>hanya tag yang dihapus
        end
    end
```

---

## 4. Sequence Diagram: Upload Foto dengan Tag Dinamis

```mermaid
sequenceDiagram
    actor Admin
    participant UI as KelolaGaleri.jsx
    participant API as api.js
    participant Backend as konten/routes.py
    participant Model as GaleriSekolah Model
    participant DB as Database (db_admin)

    Admin->>UI: Klik "+ Upload Foto"
    UI->>UI: setShowModal(true)
    
    UI->>API: getTagGaleri() - Load Tags
    API->>Backend: GET /api/konten/tag-galeri
    Backend->>Model: Query Tags
    Model->>DB: SELECT * FROM tag_galeri WHERE is_active = 1
    DB-->>Model: Tags List
    Model-->>Backend: Tags Array
    Backend-->>API: 200 OK { data: [...] }
    API-->>UI: Tags Data
    
    UI->>UI: Render Dropdown Kategori
    Note over UI: Dropdown berisi:<br/>- Umum (default)<br/>- Tag 1 (dari database)<br/>- Tag 2 (dari database)<br/>- ...
    
    Admin->>UI: Pilih File Foto
    UI->>UI: setFoto(file)
    UI->>UI: setFotoPreview(URL)
    
    Admin->>UI: Isi Judul
    Admin->>UI: Pilih Kategori (Tag)
    Note over Admin,UI: Kategori = tag.slug<br/>Contoh: "lab", "ruang-komputer"
    
    Admin->>UI: Klik "Upload"
    
    UI->>UI: Validasi
    alt File Tidak Ada
        UI->>Admin: Alert "Pilih foto terlebih dahulu"
    else File Ada
        UI->>UI: setSaving(true)
        UI->>API: uploadGaleri(formData)
        
        API->>Backend: POST /api/konten/galeri
        Note over API,Backend: Content-Type: multipart/form-data<br/>Body: { judul, deskripsi, kategori, urutan, foto }
        
        Backend->>Backend: Save File to /static/uploads/galeri/
        Backend->>Backend: Generate image_url
        
        Backend->>Model: Create GaleriSekolah Object
        Model->>DB: INSERT INTO galeri_sekolah<br/>(judul, deskripsi, image_url, kategori, urutan)
        DB-->>Model: Success (id)
        Model-->>Backend: Galeri Object
        
        Backend-->>API: 200 OK
        Note over Backend,API: { message: "Foto berhasil diupload",<br/>data: { id, judul, image_url } }
        
        API-->>UI: Success Response
        UI->>UI: setSaving(false)
        UI->>UI: setShowModal(false)
        UI->>UI: fetchData() - Refresh Galeri
        UI->>Admin: Tampilkan Sukses
        
        Note over UI,Admin: Foto muncul di galeri<br/>dengan badge kategori sesuai tag
    end
```

---

## 5. Sequence Diagram: User Lihat Fasilitas dengan Filter Tag

```mermaid
sequenceDiagram
    actor User
    participant UI as Fasilitas.jsx
    participant API as api.js
    participant Backend as konten/routes.py
    participant Model as GaleriSekolah & TagGaleri
    participant DB as Database (db_admin)

    User->>UI: Buka Halaman /fasilitas
    UI->>UI: useEffect() - Load Data
    
    par Fetch Galeri
        UI->>API: getGaleri('fasilitas')
        API->>Backend: GET /api/konten/galeri?kategori=fasilitas
        Backend->>Model: Query Galeri
        Model->>DB: SELECT * FROM galeri_sekolah<br/>WHERE kategori = 'fasilitas' AND is_active = 1
        DB-->>Model: Galeri List
        Model-->>Backend: Galeri Array
        Backend-->>API: 200 OK { data: [...] }
        API-->>UI: Galeri Data
    and Fetch Tags
        UI->>API: getTagGaleri()
        API->>Backend: GET /api/konten/tag-galeri
        Backend->>Model: Query Tags
        Model->>DB: SELECT * FROM tag_galeri<br/>WHERE is_active = 1 ORDER BY urutan
        DB-->>Model: Tags List
        Model-->>Backend: Tags Array
        Backend-->>API: 200 OK { data: [...] }
        API-->>UI: Tags Data
    end
    
    UI->>UI: setGaleri(data)
    UI->>UI: setTags(data)
    UI->>UI: Render Filter Buttons
    Note over UI: Buttons:<br/>[Semua] [Lab] [Ruang Komputer] [UKS] ...
    
    UI->>UI: Render Galeri Grid
    UI->>User: Tampilkan Halaman
    
    User->>UI: Klik Tag Filter (contoh: "Lab")
    UI->>UI: setActiveTab('lab')
    UI->>UI: Filter Logic
    Note over UI: filtered = galeri.filter(<br/>  g => g.kategori === 'lab'<br/>)
    
    UI->>UI: Re-render Galeri Grid
    UI->>User: Tampilkan Foto dengan kategori "lab"
    
    User->>UI: Klik "Semua"
    UI->>UI: setActiveTab('')
    UI->>UI: filtered = galeri (all)
    UI->>User: Tampilkan Semua Foto
```

---

## 6. Sequence Diagram: Formulir Pendaftaran - Cek Jadwal (Ditutup)

```mermaid
sequenceDiagram
    actor User
    participant UI as Pendaftaran.jsx
    participant API as api.js
    participant Backend as siswa/routes.py
    participant Model as Jadwal Model
    participant DB as Database

    User->>UI: Buka Halaman /pendaftaran
    UI->>UI: useEffect() - Load Jadwal
    
    UI->>API: GET /siswa/jadwal?tahun_ajaran=2024/2025
    API->>Backend: GET /api/siswa/jadwal
    
    Backend->>Model: Query Jadwal
    Model->>DB: SELECT * FROM jadwal<br/>WHERE tahun_ajaran = '2024/2025'
    DB-->>Model: Jadwal Object
    Model-->>Backend: Jadwal Data
    
    Backend->>Backend: Check is_open
    Note over Backend: is_open = (now >= tanggal_mulai<br/>AND now <= tanggal_selesai)
    
    Backend-->>API: 200 OK
    Note over Backend,API: {<br/>  is_open: false,<br/>  tanggal_mulai: "2026-06-10",<br/>  tanggal_selesai: "2026-06-30"<br/>}
    
    API-->>UI: Jadwal Data
    UI->>UI: setJadwalClosed(true)
    UI->>UI: setJadwalInfo(data)
    
    UI->>UI: Conditional Render
    Note over UI: if (jadwalClosed) {<br/>  return <ClosedMessage /><br/>}
    
    UI->>User: Tampilkan Pesan
    Note over UI,User: ⚠️ Pendaftaran Sedang Ditutup<br/><br/>Pendaftaran akan dibuka pada<br/>10 Juni 2026<br/><br/>[Kembali ke Beranda]
    
    User->>UI: Klik "Kembali ke Beranda"
    UI->>UI: navigate('/')
    UI->>User: Redirect ke Beranda
```

---

## 7. Sequence Diagram: Formulir Pendaftaran - Cek Jadwal (Dibuka)

```mermaid
sequenceDiagram
    actor User
    participant UI as Pendaftaran.jsx
    participant API as api.js
    participant Backend as siswa/routes.py
    participant Model as Siswa, Alamat, Keluarga, Prestasi
    participant DB as Database

    User->>UI: Buka Halaman /pendaftaran
    UI->>UI: useEffect() - Load Jadwal
    
    UI->>API: GET /siswa/jadwal?tahun_ajaran=2024/2025
    API->>Backend: GET /api/siswa/jadwal
    Backend->>Model: Query Jadwal
    Model->>DB: SELECT * FROM jadwal
    DB-->>Model: Jadwal Object
    Model-->>Backend: Jadwal Data
    
    Backend->>Backend: Check is_open
    Note over Backend: is_open = true<br/>(now dalam range tanggal)
    
    Backend-->>API: 200 OK { is_open: true, ... }
    API-->>UI: Jadwal Data
    
    UI->>UI: setJadwalClosed(false)
    UI->>UI: Render Formulir
    UI->>User: Tampilkan Form Step 1
    
    User->>UI: Isi Data Step 1-4
    User->>UI: Klik "Kirim Pendaftaran"
    
    UI->>UI: buildPayload(form)
    Note over UI: Payload:<br/>{<br/>  siswa: {...},<br/>  alamat: {...},<br/>  keluarga: [...],<br/>  prestasi: [...],<br/>  tahun_ajaran: "2024/2025"<br/>}
    
    UI->>API: POST /siswa/register
    API->>Backend: POST /api/siswa/register
    
    Backend->>Backend: Validasi Data
    
    alt Validasi Gagal
        Backend-->>API: 400 Bad Request
        API-->>UI: Error Response
        UI->>UI: setError(message)
        UI->>UI: setStep(1)
        UI->>User: Tampilkan Error
    else Validasi Sukses
        Backend->>Model: Create Siswa
        Model->>DB: INSERT INTO siswa (...)
        DB-->>Model: siswa_id
        
        Backend->>Model: Create Alamat
        Model->>DB: INSERT INTO alamat (siswa_id, ...)
        DB-->>Model: Success
        
        Backend->>Model: Create Keluarga (loop)
        loop For each keluarga
            Model->>DB: INSERT INTO keluarga (siswa_id, ...)
            DB-->>Model: Success
        end
        
        Backend->>Model: Create Prestasi (loop)
        loop For each prestasi
            Model->>DB: INSERT INTO prestasi (siswa_id, ...)
            DB-->>Model: Success
        end
        
        Backend-->>API: 200 OK
        Note over Backend,API: { message: "Pendaftaran berhasil",<br/>data: { siswa_id, ... } }
        
        API-->>UI: Success Response
        UI->>UI: setSuccess(true)
        UI->>User: Tampilkan Halaman Sukses
        Note over UI,User: ✓ Pendaftaran Berhasil!<br/><br/>Data kamu sudah kami terima.<br/><br/>[Kembali ke Beranda]
    end
```

---

## Penjelasan Sequence Diagram

### 1-3. Kelola Tag Galeri (Tambah, Edit, Hapus)
**Aktor**: Admin
**Flow**:
- Admin interaksi dengan UI (KelolaGaleri.jsx)
- UI kirim request ke API service (api.js)
- API forward ke Backend (konten/routes.py)
- Backend proses dengan Model (TagGaleri)
- Model query/update Database
- Response balik ke UI
- UI update state dan tampilan

**Key Points**:
- **Auto-generate Slug**: Backend generate slug dari nama tag
- **Validasi Duplikat**: Cek slug di database sebelum insert/update
- **Cascade Update**: Setelah CRUD, UI refresh filter & dropdown

---

### 4. Upload Foto dengan Tag Dinamis
**Aktor**: Admin
**Flow**:
- Load tags dari API untuk dropdown
- Admin pilih file, isi form, pilih kategori (tag)
- Submit → Backend save file & data
- Kategori disimpan sebagai slug tag
- Refresh galeri

**Key Points**:
- **Dropdown Dinamis**: Kategori diambil dari tag database
- **Relasi**: `galeri.kategori` = `tag.slug`
- **File Upload**: Foto disimpan di `/static/uploads/galeri/`

---

### 5. User Lihat Fasilitas
**Aktor**: User (Pengunjung)
**Flow**:
- Load galeri dan tags secara parallel
- Render filter buttons dari tags
- User klik tag → Filter galeri by kategori
- Re-render hasil filter

**Key Points**:
- **Parallel Fetch**: Galeri dan tags di-fetch bersamaan
- **Client-side Filter**: Filter dilakukan di frontend
- **Responsive**: Smooth transition saat filter

---

### 6-7. Formulir Pendaftaran dengan Cek Jadwal
**Aktor**: User (Calon Siswa)
**Flow**:
- Load jadwal dari API
- Cek `is_open` status
- **Jika Ditutup**: Tampilkan pesan + tanggal pembukaan
- **Jika Dibuka**: Tampilkan formulir lengkap
- Submit → Backend save data ke multiple tables

**Key Points**:
- **Conditional Render**: Form hanya muncul jika `is_open = true`
- **Multi-table Insert**: Data disimpan ke siswa, alamat, keluarga, prestasi
- **Transaction**: Backend handle insert ke multiple tables

---

## Teknologi yang Digunakan

### Frontend:
- **React**: UI components
- **React Router**: Navigation
- **Axios**: HTTP client
- **State Management**: useState, useEffect

### Backend:
- **FastAPI**: Web framework
- **SQLAlchemy**: ORM
- **Pydantic**: Data validation
- **Python**: Business logic

### Database:
- **MySQL**: Relational database
- **Tables**: tag_galeri, galeri_sekolah, siswa, alamat, keluarga, prestasi, jadwal

---

## API Endpoints Summary

### Tag Galeri:
- `GET /api/konten/tag-galeri` - Get all tags
- `POST /api/konten/tag-galeri` - Create tag
- `PUT /api/konten/tag-galeri/:id` - Update tag
- `DELETE /api/konten/tag-galeri/:id` - Delete tag

### Galeri:
- `GET /api/konten/galeri?kategori=...` - Get galeri by kategori
- `POST /api/konten/galeri` - Upload foto

### Jadwal & Pendaftaran:
- `GET /api/siswa/jadwal?tahun_ajaran=...` - Get jadwal status
- `POST /api/siswa/register` - Submit pendaftaran
