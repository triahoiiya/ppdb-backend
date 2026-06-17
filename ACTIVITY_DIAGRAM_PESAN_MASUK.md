# Activity Diagram - Admin Pesan Masuk

## Format Diagram
Activity Diagram menggunakan format swimlane dengan 2 kolom:
- **Admin**: Aktivitas yang dilakukan oleh admin
- **Sistem/Backend**: Proses yang dilakukan oleh sistem

---

## 1. Kelola Pesan Masuk

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                        ACTIVITY DIAGRAM: KELOLA PESAN MASUK                         │
├──────────────────────────────────────────┬──────────────────────────────────────────┤
│                  Admin                   │            Sistem / Backend              │
├──────────────────────────────────────────┼──────────────────────────────────────────┤
│                                          │                                          │
│              ● Mulai                     │                                          │
│                │                         │                                          │
│                ▼                         │                                          │
│      ┌──────────────────┐                │                                          │
│      │ Akses Halaman    │                │         ┌──────────────────┐             │
│      │ Pesan Masuk      │───────────────────────>│ Ambil & Tampilkan│             │
│      └──────────────────┘                │         │ Daftar Pesan     │             │
│                │                         │         └────────┬─────────┘             │
│                │                         │                  │                       │
│                │                         │<─────────────────┘                       │
│                ▼                         │                                          │
│         ┌────────────┐                   │                                          │
│         │ Pilih Aksi │                   │                                          │
│         └─────┬──────┘                   │                                          │
│               │                          │                                          │
│      ┌────────┼────────┬─────────┐       │                                          │
│      │        │        │         │       │                                          │
│      ▼        ▼        ▼         ▼       │                                          │
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐    │                                          │
│  │Filter│ │Lihat │ │Toggle│ │Hapus │    │                                          │
│  └───┬──┘ └───┬──┘ └───┬──┘ └───┬──┘    │                                          │
│      │        │        │        │        │                                          │
│      │        │        │        │        │                                          │
│      ▼        ▼        ▼        ▼        │                                          │
│  ┌────────────────────────────────┐      │                                          │
│  │ Pilih Filter (Semua/Belum/     │      │         ┌──────────────────┐             │
│  │ Sudah Dibaca)                  │─────────────>│ Query Database   │             │
│  └────────────────────────────────┘      │         │ dengan Filter    │             │
│                │                         │         └────────┬─────────┘             │
│                │                         │                  │                       │
│                │                         │<─────────────────┘                       │
│                ▼                         │                                          │
│      ┌──────────────────┐                │                                          │
│      │ Lihat Daftar     │                │                                          │
│      │ Terfilter        │                │                                          │
│      └──────────────────┘                │                                          │
│                │                         │                                          │
│                ▼                         │                                          │
│      ┌──────────────────┐                │                                          │
│      │ Klik "Lihat"     │                │         ┌──────────────────┐             │
│      │ Detail           │───────────────────────>│ Ambil Detail &   │             │
│      └──────────────────┘                │         │ Mark as Read     │             │
│                │                         │         └────────┬─────────┘             │
│                │                         │                  │                       │
│                │                         │<─────────────────┘                       │
│                ▼                         │                                          │
│      ┌──────────────────┐                │                                          │
│      │ Tampilkan Modal  │                │                                          │
│      │ Detail Pesan     │                │                                          │
│      └────────┬─────────┘                │                                          │
│               │                          │                                          │
│         ┌─────┴─────┐                    │                                          │
│         │           │                    │                                          │
│         ▼           ▼                    │                                          │
│    ┌────────┐  ┌────────┐               │                                          │
│    │ Balas  │  │ Tutup  │               │                                          │
│    └───┬────┘  └───┬────┘               │                                          │
│        │           │                     │                                          │
│        ▼           │                     │                                          │
│  ┌──────────────┐  │                     │                                          │
│  │ Isi Balasan  │  │                     │                                          │
│  └──────┬───────┘  │                     │                                          │
│         │          │                     │                                          │
│         ▼          │                     │                                          │
│  ┌──────────────┐  │                     │                                          │
│  │ Klik "Kirim" │  │                     │         ┌──────────────────┐             │
│  └──────┬───────┘  │                     │         │ Validasi Input   │             │
│         │          │                     │         └────────┬─────────┘             │
│         │──────────────────────────────────────────────────>│                       │
│         │          │                     │                  │                       │
│         │          │                     │              ┌───┴───┐                   │
│         │          │                     │              │Valid? │                   │
│         │          │                     │              └───┬───┘                   │
│         │          │                     │                  │                       │
│         │          │                     │         Tidak    │    Valid              │
│         │          │                     │         ┌────────┴────────┐              │
│         │          │                     │         ▼                 ▼              │
│         │          │                     │   ┌──────────┐    ┌──────────────┐      │
│         │          │                     │   │ Tampilkan│    │ Kirim Email  │      │
│         │          │                     │   │  Error   │    │ via SMTP     │      │
│         │          │                     │   └────┬─────┘    └──────┬───────┘      │
│         │          │                     │        │                 │              │
│         │<─────────────────────────────────────────┘                 │              │
│         │          │                     │                           │              │
│         │          │                     │                  ┌────────┴────────┐     │
│         │          │                     │                  │ Update Status   │     │
│         │          │                     │                  │ is_read = true  │     │
│         │          │                     │                  └────────┬────────┘     │
│         │          │                     │                           │              │
│         │          │                     │<──────────────────────────┘              │
│         │          │                     │                                          │
│         ▼          │                     │                                          │
│  ┌──────────────┐  │                     │                                          │
│  │ Notifikasi   │  │                     │                                          │
│  │ Sukses       │  │                     │                                          │
│  └──────┬───────┘  │                     │                                          │
│         │          │                     │                                          │
│         └──────────┴─────────────────────┤                                          │
│                    │                     │                                          │
│                    ▼                     │                                          │
│              ┌──────────┐                │         ┌──────────────────┐             │
│              │ Refresh  │───────────────────────>│ Reload Data      │             │
│              └──────────┘                │         └────────┬─────────┘             │
│                    │                     │                  │                       │
│                    │                     │<─────────────────┘                       │
│                    ▼                     │                                          │
│              ● Selesai                   │                                          │
│                                          │                                          │
└──────────────────────────────────────────┴──────────────────────────────────────────┘
```

## 2. Flow Spesifik: Membalas Pesan

```mermaid
flowchart TD
    Start([Admin Buka Detail Pesan]) --> ClickReply[Klik Tombol Balas]
    ClickReply --> ShowForm[Tampilkan Form Balasan]
    
    ShowForm --> FormContent[Form Berisi:<br/>- Email tujuan readonly<br/>- Nama penerima readonly<br/>- Pesan asli readonly<br/>- Textarea balasan]
    
    FormContent --> AdminType[Admin Ketik Balasan]
    AdminType --> ClickSend[Klik Kirim Balasan]
    
    ClickSend --> Validate{Validasi Input}
    Validate -->|Kosong| ErrorEmpty[Error: Pesan tidak boleh kosong]
    ErrorEmpty --> AdminType
    
    Validate -->|Valid| PrepareEmail[Siapkan Data Email]
    PrepareEmail --> EmailData[Data Email:<br/>- To: email pengirim<br/>- Subject: Re: Pesan Kontak<br/>- Body: Template HTML]
    
    EmailData --> ConnectSMTP[Koneksi ke SMTP Server]
    ConnectSMTP --> SMTPCheck{Koneksi<br/>Berhasil?}
    SMTPCheck -->|Gagal| ErrorSMTP[Error: Gagal koneksi SMTP]
    ErrorSMTP --> ShowForm
    
    SMTPCheck -->|Berhasil| SendMail[Kirim Email]
    SendMail --> SendCheck{Email<br/>Terkirim?}
    SendCheck -->|Gagal| ErrorSend[Error: Gagal mengirim email]
    ErrorSend --> ShowForm
    
    SendCheck -->|Berhasil| MarkRead[Tandai Pesan Sebagai Sudah Dibaca]
    MarkRead --> UpdateDB[(Update Database)]
    UpdateDB --> CloseForm[Tutup Form]
    CloseForm --> ShowSuccess[Tampilkan Notifikasi:<br/>Balasan berhasil dikirim]
    ShowSuccess --> RefreshList[Refresh Daftar Pesan]
    RefreshList --> End([Selesai])
    
    style Start fill:#e1f5e1
    style End fill:#e1f5e1
    style UpdateDB fill:#e3f2fd
    style ShowSuccess fill:#c8e6c9
    style ErrorEmpty fill:#ffcdd2
    style ErrorSMTP fill:#ffcdd2
    style ErrorSend fill:#ffcdd2
    style SendMail fill:#fff3e0
```

## 3. Flow Spesifik: Filter Pesan

```mermaid
flowchart TD
    Start([Admin di Halaman Pesan]) --> ShowFilter[Tampilkan Dropdown Filter]
    ShowFilter --> CurrentFilter[Filter Saat Ini: Semua Pesan]
    
    CurrentFilter --> AdminSelect{Admin Pilih Filter}
    AdminSelect -->|Semua Pesan| FilterAll[Set filter = null]
    AdminSelect -->|Belum Dibaca| FilterUnread[Set filter = is_read:false]
    AdminSelect -->|Sudah Dibaca| FilterRead[Set filter = is_read:true]
    
    FilterAll --> CallAPI1[GET /pesan/admin/list]
    FilterUnread --> CallAPI2[GET /pesan/admin/list?is_read=false]
    FilterRead --> CallAPI3[GET /pesan/admin/list?is_read=true]
    
    CallAPI1 --> ProcessData[Proses Response Data]
    CallAPI2 --> ProcessData
    CallAPI3 --> ProcessData
    
    ProcessData --> UpdateTable[Update Tabel dengan Data Baru]
    UpdateTable --> UpdateCount[Update Counter:<br/>- Total Pesan<br/>- Belum Dibaca]
    
    UpdateCount --> ShowResult{Ada Data?}
    ShowResult -->|Tidak| ShowEmpty[Tampilkan:<br/>Tidak ada pesan]
    ShowResult -->|Ya| ShowTable[Tampilkan Tabel Pesan]
    
    ShowEmpty --> End([Selesai])
    ShowTable --> End
    
    style Start fill:#e1f5e1
    style End fill:#e1f5e1
    style ShowTable fill:#c8e6c9
```

## 4. Flow Spesifik: Hapus Pesan

```mermaid
flowchart TD
    Start([Admin Pilih Pesan]) --> ClickDelete[Klik Tombol Hapus]
    ClickDelete --> ShowConfirm[Tampilkan Dialog Konfirmasi]
    
    ShowConfirm --> ConfirmDialog[Dialog:<br/>Apakah Anda yakin ingin<br/>menghapus pesan ini?]
    
    ConfirmDialog --> AdminDecide{Admin Pilih}
    AdminDecide -->|Batal| CancelDelete[Tutup Dialog]
    CancelDelete --> End([Selesai])
    
    AdminDecide -->|Ya, Hapus| CallDeleteAPI[DELETE /pesan/admin/:id]
    CallDeleteAPI --> CheckPesan{Pesan<br/>Ditemukan?}
    
    CheckPesan -->|Tidak| Error404[Error 404:<br/>Pesan tidak ditemukan]
    Error404 --> ShowError[Tampilkan Notifikasi Error]
    ShowError --> End
    
    CheckPesan -->|Ya| DeleteDB[(Hapus dari Database)]
    DeleteDB --> DeleteSuccess{Berhasil?}
    
    DeleteSuccess -->|Gagal| ErrorDB[Error Database]
    ErrorDB --> ShowError
    
    DeleteSuccess -->|Berhasil| RemoveRow[Hapus Baris dari Tabel]
    RemoveRow --> UpdateCounter[Update Counter Pesan]
    UpdateCounter --> ShowSuccess[Tampilkan Notifikasi:<br/>Pesan berhasil dihapus]
    ShowSuccess --> CheckEmpty{Tabel<br/>Kosong?}
    
    CheckEmpty -->|Ya| ShowEmptyState[Tampilkan:<br/>Tidak ada pesan]
    CheckEmpty -->|Tidak| KeepTable[Tetap Tampilkan Tabel]
    
    ShowEmptyState --> End
    KeepTable --> End
    
    style Start fill:#e1f5e1
    style End fill:#e1f5e1
    style DeleteDB fill:#e3f2fd
    style ShowSuccess fill:#c8e6c9
    style ShowError fill:#ffcdd2
    style Error404 fill:#ffcdd2
    style ErrorDB fill:#ffcdd2
```

## Keterangan Warna

- 🟢 **Hijau Muda**: Start/End point
- 🔵 **Biru Muda**: Operasi Database
- 🟡 **Kuning Muda**: Operasi Email/External Service
- 🟢 **Hijau**: Notifikasi Sukses
- 🔴 **Merah Muda**: Error/Gagal

## Fitur Utama

### 1. **Melihat Daftar Pesan**
- Pagination (default 50 per halaman)
- Filter berdasarkan status baca
- Badge notifikasi untuk pesan belum dibaca
- Sorting berdasarkan tanggal terbaru

### 2. **Melihat Detail Pesan**
- Auto mark as read saat dibuka
- Tampilkan informasi lengkap pengirim
- Tampilkan isi pesan lengkap
- Opsi untuk balas atau hapus

### 3. **Membalas Pesan**
- Form balasan dengan template
- Kirim email langsung ke pengirim
- Validasi input sebelum kirim
- Notifikasi sukses/gagal

### 4. **Toggle Status Baca**
- Ubah status tanpa buka detail
- Update real-time di UI
- Update counter belum dibaca

### 5. **Hapus Pesan**
- Konfirmasi sebelum hapus
- Hapus permanen dari database
- Update UI setelah hapus

### 6. **Filter Pesan**
- Semua Pesan
- Belum Dibaca
- Sudah Dibaca
