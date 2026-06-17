# Activity Diagram - Fitur Baru

## 1. Activity Diagram: Kelola Tag Galeri (Admin)

```
┌─────────────────────────────────────────────────────────────────┐
│                          Admin                                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ● Start                                                         │
│    │                                                              │
│    ▼                                                              │
│  ┌──────────────────────────────┐                               │
│  │ Admin masuk ke halaman       │                               │
│  │ Galeri Sekolah               │                               │
│  └──────────────┬───────────────┘                               │
│                 │                                                 │
│                 ▼                                                 │
│  ┌──────────────────────────────┐                               │
│  │ Admin klik "Kelola Tag"      │                               │
│  └──────────────┬───────────────┘                               │
│                 │                                                 │
│                 ▼                                                 │
│  ┌──────────────────────────────┐                               │
│  │ Sistem memunculkan modal     │                               │
│  │ dengan daftar tag            │                               │
│  └──────────────┬───────────────┘                               │
│                 │                                                 │
│                 ▼                                                 │
│         ┌───────┴───────┐                                        │
│         │ Pilih Aksi?   │                                        │
│         └───┬───┬───┬───┘                                        │
│             │   │   │                                             │
│    ┌────────┘   │   └────────┐                                  │
│    │            │            │                                   │
│    ▼            ▼            ▼                                   │
│ Tambah       Edit        Hapus                                  │
│    │            │            │                                   │
│    ▼            ▼            ▼                                   │
│ Isi form    Edit data   Konfirmasi                              │
│    │            │            │                                   │
│    ▼            ▼            ▼                                   │
│ Validasi    Validasi    Hapus tag                               │
│    │            │            │                                   │
│    ▼            ▼            ▼                                   │
│ Simpan      Update      Refresh                                 │
│    │            │            │                                   │
│    └────────┬───┴────────────┘                                  │
│             │                                                     │
│             ▼                                                     │
│  ┌──────────────────────────────┐                               │
│  │ Tampilkan notifikasi sukses  │                               │
│  └──────────────┬───────────────┘                               │
│                 │                                                 │
│                 ▼                                                 │
│  ● END                                                           │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. Activity Diagram: Formulir Pendaftaran dengan Cek Jadwal


graph TD
    Start([User Buka Halaman Pendaftaran]) --> LoadPage[Load Halaman]
    LoadPage --> FetchJadwal[Fetch Jadwal: GET /api/siswa/jadwal]
    FetchJadwal --> CheckJadwal{Cek Status Jadwal}
    
    %% Jika Ditutup
    CheckJadwal -->|is_open = false| ShowClosed[Tampilkan Pesan 'Pendaftaran Ditutup']
    ShowClosed --> ShowDate[Tampilkan Tanggal Pembukaan]
    ShowDate --> ShowButton[Tampilkan Tombol 'Kembali']
    ShowButton --> ClickBack{User Klik Kembali?}
    ClickBack -->|Ya| BackHome[Redirect ke Beranda]
    ClickBack -->|Tidak| WaitClosed[Tunggu di Halaman]
    BackHome --> EndClosed([Selesai])
    WaitClosed --> EndClosed
    
    %% Jika Dibuka
    CheckJadwal -->|is_open = true| ShowForm[Tampilkan Formulir]
    ShowForm --> Step1[Step 1: Data Siswa]
    
    %% Step 1
    Step1 --> FillStep1[Isi Data Pribadi Siswa]
    FillStep1 --> ClickNext1[Klik 'Lanjut']
    ClickNext1 --> ValidateStep1{Validasi Step 1}
    ValidateStep1 -->|Invalid| ShowError1[Tampilkan Error]
    ShowError1 --> FillStep1
    ValidateStep1 -->|Valid| Step2[Step 2: Alamat]
    
    %% Step 2
    Step2 --> FillStep2[Isi Data Alamat]
    FillStep2 --> ActionStep2{Pilih Aksi}
    ActionStep2 -->|Kembali| Step1
    ActionStep2 -->|Lanjut| ClickNext2[Klik 'Lanjut']
    ClickNext2 --> ValidateStep2{Validasi Step 2}
    ValidateStep2 -->|Invalid| ShowError2[Tampilkan Error]
    ShowError2 --> FillStep2
    ValidateStep2 -->|Valid| Step3[Step 3: Data Keluarga]
    
    %% Step 3
    Step3 --> FillStep3[Isi Data Ayah & Ibu]
    FillStep3 --> ActionStep3{Pilih Aksi}
    ActionStep3 -->|Kembali| Step2
    ActionStep3 -->|Lanjut| ClickNext3[Klik 'Lanjut']
    ClickNext3 --> ValidateStep3{Validasi Step 3}
    ValidateStep3 -->|Invalid| ShowError3[Tampilkan Error]
    ShowError3 --> FillStep3
    ValidateStep3 -->|Valid| Step4[Step 4: Prestasi]
    
    %% Step 4
    Step4 --> FillStep4[Isi Data Wali & Prestasi]
    FillStep4 --> ReviewData[Review Ringkasan Data]
    ReviewData --> ActionStep4{Pilih Aksi}
    ActionStep4 -->|Kembali| Step3
    ActionStep4 -->|Kirim| ClickSubmit[Klik 'Kirim Pendaftaran']
    
    %% Submit
    ClickSubmit --> BuildPayload[Build Payload JSON]
    BuildPayload --> PostRegister[POST /api/siswa/register]
    PostRegister --> ProcessBackend{Backend Process}
    
    ProcessBackend -->|Error| ShowErrorSubmit[Tampilkan Error]
    ShowErrorSubmit --> BackToStep1[Kembali ke Step 1]
    BackToStep1 --> Step1
    
    ProcessBackend -->|Success| SaveSiswa[(Simpan Data Siswa)]
    SaveSiswa --> SaveAlamat[(Simpan Alamat)]
    SaveAlamat --> SaveKeluarga[(Simpan Keluarga)]
    SaveKeluarga --> SavePrestasi[(Simpan Prestasi)]
    SavePrestasi --> ShowSuccess[Tampilkan Halaman Sukses]
    ShowSuccess --> ShowMessage[Pesan: 'Pendaftaran Berhasil']
    ShowMessage --> ShowBackButton[Tombol 'Kembali ke Beranda']
    ShowBackButton --> ClickBackSuccess{User Klik Kembali?}
    ClickBackSuccess -->|Ya| BackHomeSuccess[Redirect ke Beranda]
    ClickBackSuccess -->|Tidak| StaySuccess[Tetap di Halaman Sukses]
    BackHomeSuccess --> EndSuccess([Selesai])
    StaySuccess --> EndSuccess

    style Start fill:#e1f5e1
    style EndClosed fill:#ffe1e1
    style EndSuccess fill:#ffe1e1
    style SaveSiswa fill:#e3f2fd
    style SaveAlamat fill:#e3f2fd
    style SaveKeluarga fill:#e3f2fd
    style SavePrestasi fill:#e3f2fd
    style ShowClosed fill:#fff3e0
    style ShowError1 fill:#ffebee
    style ShowError2 fill:#ffebee
    style ShowError3 fill:#ffebee
    style ShowErrorSubmit fill:#ffebee
    style ShowSuccess fill:#e8f5e9
```

---

## 3. Activity Diagram: User Lihat Fasilitas dengan Filter Tag Dinamis

```mermaid
graph TD
    Start([User Buka Halaman Fasilitas]) --> LoadPage[Load Halaman]
    LoadPage --> FetchData{Fetch Data}
    FetchData --> FetchGaleri[GET /api/konten/galeri?kategori=fasilitas]
    FetchData --> FetchTags[GET /api/konten/tag-galeri]
    
    FetchGaleri --> DisplayGaleri[Tampilkan Galeri]
    FetchTags --> DisplayTags[Tampilkan Filter Tag Dinamis]
    
    DisplayGaleri --> UserAction{User Action}
    DisplayTags --> UserAction
    
    UserAction -->|Klik 'Semua'| ShowAll[Tampilkan Semua Foto]
    UserAction -->|Klik Tag| FilterByTag[Filter by Tag Slug]
    
    ShowAll --> DisplayAll[Tampilkan Semua Galeri]
    FilterByTag --> FilterLogic[Filter: kategori == tag.slug]
    FilterLogic --> DisplayFiltered[Tampilkan Hasil Filter]
    
    DisplayAll --> UserAction
    DisplayFiltered --> UserAction
    
    UserAction -->|Selesai| End([Selesai])

    style Start fill:#e1f5e1
    style End fill:#ffe1e1
    style DisplayAll fill:#e8f5e9
    style DisplayFiltered fill:#e8f5e9
```

---

## Penjelasan Activity Diagram

### 1. Kelola Tag Galeri
**Aktor**: Admin

**Flow Utama**:
1. Admin login dan buka halaman Galeri Sekolah
2. Sistem load galeri dan tag dari API
3. Admin klik "Kelola Tag" → Modal terbuka
4. Admin bisa:
   - **Tambah Tag**: Isi nama & urutan → Generate slug → Cek duplikat → Simpan
   - **Edit Tag**: Pilih tag → Edit data → Update slug → Cek duplikat → Update
   - **Hapus Tag**: Pilih tag → Konfirmasi → Hapus dari database
5. Setiap aksi akan refresh UI (filter & dropdown)

**Validasi**:
- Nama tag tidak boleh kosong
- Slug harus unique (auto-generate dari nama)
- Konfirmasi sebelum hapus

---

### 2. Formulir Pendaftaran dengan Cek Jadwal
**Aktor**: User (Calon Siswa/Orang Tua)

**Flow Utama**:
1. User buka halaman `/pendaftaran`
2. Sistem fetch jadwal dari API
3. **Jika Ditutup**:
   - Tampilkan pesan "Pendaftaran Ditutup"
   - Tampilkan tanggal pembukaan
   - Tombol "Kembali ke Beranda"
4. **Jika Dibuka**:
   - Tampilkan formulir 4 step
   - Step 1: Data Siswa (NIK, nama, jenis kelamin, dll)
   - Step 2: Alamat (alamat lengkap, RT/RW, dll)
   - Step 3: Data Keluarga (ayah, ibu)
   - Step 4: Prestasi & Wali (opsional)
5. Setiap step ada validasi
6. Submit → Backend simpan data → Tampilkan sukses

**Validasi**:
- Field wajib harus diisi
- NIK harus 16 digit
- Format tanggal harus benar

---

### 3. User Lihat Fasilitas
**Aktor**: User (Pengunjung)

**Flow Utama**:
1. User buka halaman `/fasilitas`
2. Sistem fetch galeri dan tag
3. Tampilkan filter tag dinamis (dari database)
4. User klik tag → Filter galeri by kategori
5. User klik "Semua" → Tampilkan semua foto

**Fitur**:
- Filter dinamis (tag dari database)
- Smooth transition saat filter
- Responsive design

---

## Catatan Teknis

### Kelola Tag:
- **Auto-generate Slug**: `"Lab Komputer"` → `"lab-komputer"`
- **Validasi Duplikat**: Berdasarkan slug, bukan nama
- **Cascade Update**: Saat tag diupdate, filter & dropdown otomatis update

### Cek Jadwal:
- **API Endpoint**: `/api/siswa/jadwal?tahun_ajaran=2024/2025`
- **Response**: `{ is_open: boolean, tanggal_mulai: date, tanggal_selesai: date }`
- **Logic**: `is_open = true` → Tampilkan form, `is_open = false` → Tampilkan pesan

### Filter Dinamis:
- **Tag dari Database**: Tidak hardcoded
- **Relasi**: `galeri.kategori` = `tag.slug`
- **Update Real-time**: Saat admin tambah tag, langsung muncul di filter
