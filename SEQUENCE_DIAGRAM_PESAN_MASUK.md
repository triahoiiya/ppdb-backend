# Sequence Diagram - Admin Pesan Masuk

## Format Diagram
Diagram menggunakan format standar UML dengan:
- **Actor**: Admin
- **Components**: Frontend, Backend API, Database
- **Interactions**: Request (solid line) dan Response (dashed line)

---

## 1. Melihat Daftar Pesan

```
┌─────┐                  ┌──────────┐              ┌─────────────┐              ┌──────────┐
│Admin│                  │ Frontend │              │ Backend API │              │ Database │
└──┬──┘                  └────┬─────┘              └──────┬──────┘              └────┬─────┘
   │                          │                           │                          │
   │ 1. Akses /pesan-masuk    │                           │                          │
   │─────────────────────────>│                           │                          │
   │                          │                           │                          │
   │  2. Tampilkan Halaman    │                           │                          │
   │<─────────────────────────│                           │                          │
   │                          │                           │                          │
   │                          │ 3. GET /pesan/admin/list  │                          │
   │                          │──────────────────────────>│                          │
   │                          │                           │                          │
   │                          │                           │ 4. Query pesan_kontak    │
   │                          │                           │─────────────────────────>│
   │                          │                           │                          │
   │                          │                           │  5. Data pesan           │
   │                          │                           │<─────────────────────────│
   │                          │                           │                          │
   │                          │  6. Response {items,      │                          │
   │                          │     total, unread_count}  │                          │
   │                          │<──────────────────────────│                          │
   │                          │                           │                          │
   │  7. Tampilkan Tabel      │                           │                          │
   │     Pesan + Badge        │                           │                          │
   │<─────────────────────────│                           │                          │
   │                          │                           │                          │
```

**Keterangan:**
- Step 1-2: Admin membuka halaman Pesan Masuk
- Step 3-6: Frontend fetch data dari backend
- Step 7: Tampilkan tabel dengan badge notifikasi untuk pesan belum dibaca

---

## 2. Melihat Detail Pesan

```
┌─────┐                  ┌──────────┐              ┌─────────────┐              ┌──────────┐
│Admin│                  │ Frontend │              │ Backend API │              │ Database │
└──┬──┘                  └────┬─────┘              └──────┬──────┘              └────┬─────┘
   │                          │                           │                          │
   │ 1. Klik "Lihat"          │                           │                          │
   │─────────────────────────>│                           │                          │
   │                          │                           │                          │
   │                          │ 2. GET /pesan/admin/{id}  │                          │
   │                          │──────────────────────────>│                          │
   │                          │                           │                          │
   │                          │                           │ 3. SELECT pesan          │
   │                          │                           │─────────────────────────>│
   │                          │                           │                          │
   │                          │                           │  4. Data pesan           │
   │                          │                           │<─────────────────────────│
   │                          │                           │                          │
   │                          │                           │ 5. UPDATE is_read=true   │
   │                          │                           │─────────────────────────>│
   │                          │                           │                          │
   │                          │                           │  6. Update success       │
   │                          │                           │<─────────────────────────│
   │                          │                           │                          │
   │                          │  7. Response detail pesan │                          │
   │                          │<──────────────────────────│                          │
   │                          │                           │                          │
   │  8. Tampilkan Modal      │                           │                          │
   │     Detail Pesan         │                           │                          │
   │<─────────────────────────│                           │                          │
   │                          │                           │                          │
```

**Keterangan:**
- Step 1-4: Admin klik lihat detail, sistem ambil data pesan
- Step 5-6: Auto mark as read jika pesan belum dibaca
- Step 7-8: Tampilkan modal dengan detail lengkap

---

## 3. Membalas Pesan via Email

```
┌─────┐         ┌──────────┐         ┌─────────────┐         ┌──────────┐         ┌──────────┐
│Admin│         │ Frontend │         │ Backend API │         │ Database │         │   SMTP   │
└──┬──┘         └────┬─────┘         └──────┬──────┘         └────┬─────┘         └────┬─────┘
   │                 │                      │                      │                    │
   │ 1. Klik Balas   │                      │                      │                    │
   │────────────────>│                      │                      │                    │
   │                 │                      │                      │                    │
   │ 2. Form Balasan │                      │                      │                    │
   │<────────────────│                      │                      │                    │
   │                 │                      │                      │                    │
   │ 3. Tulis Pesan  │                      │                      │                    │
   │────────────────>│                      │                      │                    │
   │                 │                      │                      │                    │
   │ 4. Submit       │                      │                      │                    │
   │────────────────>│                      │                      │                    │
   │                 │                      │                      │                    │
   │                 │ 5. POST /pesan/      │                      │                    │
   │                 │    admin/{id}/balas  │                      │                    │
   │                 │─────────────────────>│                      │                    │
   │                 │                      │                      │                    │
   │                 │                      │ 6. SELECT pesan      │                    │
   │                 │                      │─────────────────────>│                    │
   │                 │                      │                      │                    │
   │                 │                      │  7. Data pesan       │                    │
   │                 │                      │<─────────────────────│                    │
   │                 │                      │                      │                    │
   │                 │                      │ 8. Send email        │                    │
   │                 │                      │──────────────────────────────────────────>│
   │                 │                      │                      │                    │
   │                 │                      │  9. Email sent       │                    │
   │                 │                      │<──────────────────────────────────────────│
   │                 │                      │                      │                    │
   │                 │                      │ 10. UPDATE is_read   │                    │
   │                 │                      │─────────────────────>│                    │
   │                 │                      │                      │                    │
   │                 │                      │  11. Success         │                    │
   │                 │                      │<─────────────────────│                    │
   │                 │                      │                      │                    │
   │                 │  12. Response success│                      │                    │
   │                 │<─────────────────────│                      │                    │
   │                 │                      │                      │                    │
   │ 13. Notifikasi  │                      │                      │                    │
   │    "Berhasil"   │                      │                      │                    │
   │<────────────────│                      │                      │                    │
   │                 │                      │                      │                    │
```

**Keterangan:**
- Step 1-4: Admin menulis dan submit balasan
- Step 5-7: Backend ambil data pesan dari database
- Step 8-9: Kirim email via SMTP (smtp.gmail.com:587)
- Step 10-11: Update status pesan menjadi sudah dibaca
- Step 12-13: Tampilkan notifikasi sukses

---

## 4. Toggle Status Baca

```
┌─────┐                  ┌──────────┐              ┌─────────────┐              ┌──────────┐
│Admin│                  │ Frontend │              │ Backend API │              │ Database │
└──┬──┘                  └────┬─────┘              └──────┬──────┘              └────┬─────┘
   │                          │                           │                          │
   │ 1. Klik Toggle Status    │                           │                          │
   │─────────────────────────>│                           │                          │
   │                          │                           │                          │
   │                          │ 2. PATCH /pesan/admin/    │                          │
   │                          │    {id}/toggle-read       │                          │
   │                          │──────────────────────────>│                          │
   │                          │                           │                          │
   │                          │                           │ 3. SELECT pesan          │
   │                          │                           │─────────────────────────>│
   │                          │                           │                          │
   │                          │                           │  4. Data pesan           │
   │                          │                           │<─────────────────────────│
   │                          │                           │                          │
   │                          │                           │ 5. UPDATE is_read        │
   │                          │                           │    = NOT is_read         │
   │                          │                           │─────────────────────────>│
   │                          │                           │                          │
   │                          │                           │  6. Update success       │
   │                          │                           │<─────────────────────────│
   │                          │                           │                          │
   │                          │  7. Response {is_read,    │                          │
   │                          │     message}              │                          │
   │                          │<──────────────────────────│                          │
   │                          │                           │                          │
   │  8. Update UI            │                           │                          │
   │     (Badge + Warna)      │                           │                          │
   │<─────────────────────────│                           │                          │
   │                          │                           │                          │
```

**Keterangan:**
- Step 1-4: Admin toggle status, sistem ambil data pesan
- Step 5-6: Update status baca (flip boolean)
- Step 7-8: Update UI tanpa reload halaman

---

## 5. Menghapus Pesan

```
┌─────┐                  ┌──────────┐              ┌─────────────┐              ┌──────────┐
│Admin│                  │ Frontend │              │ Backend API │              │ Database │
└──┬──┘                  └────┬─────┘              └──────┬──────┘              └────┬─────┘
   │                          │                           │                          │
   │ 1. Klik "Hapus"          │                           │                          │
   │─────────────────────────>│                           │                          │
   │                          │                           │                          │
   │ 2. Konfirmasi Dialog     │                           │                          │
   │<─────────────────────────│                           │                          │
   │                          │                           │                          │
   │ 3. Ya, Hapus             │                           │                          │
   │─────────────────────────>│                           │                          │
   │                          │                           │                          │
   │                          │ 4. DELETE /pesan/         │                          │
   │                          │    admin/{id}             │                          │
   │                          │──────────────────────────>│                          │
   │                          │                           │                          │
   │                          │                           │ 5. SELECT pesan          │
   │                          │                           │─────────────────────────>│
   │                          │                           │                          │
   │                          │                           │  6. Data pesan           │
   │                          │                           │<─────────────────────────│
   │                          │                           │                          │
   │                          │                           │ 7. DELETE pesan          │
   │                          │                           │─────────────────────────>│
   │                          │                           │                          │
   │                          │                           │  8. Delete success       │
   │                          │                           │<─────────────────────────│
   │                          │                           │                          │
   │                          │  9. Response success      │                          │
   │                          │<──────────────────────────│                          │
   │                          │                           │                          │
   │  10. Hapus dari Tabel    │                           │                          │
   │      + Notifikasi        │                           │                          │
   │<─────────────────────────│                           │                          │
   │                          │                           │                          │
```

**Keterangan:**
- Step 1-3: Admin klik hapus dan konfirmasi
- Step 4-6: Backend cek apakah pesan ada
- Step 7-8: Hapus pesan dari database
- Step 9-10: Update UI dan tampilkan notifikasi

---

## 6. Filter Pesan

```
┌─────┐                  ┌──────────┐              ┌─────────────┐              ┌──────────┐
│Admin│                  │ Frontend │              │ Backend API │              │ Database │
└──┬──┘                  └────┬─────┘              └──────┬──────┘              └────┬─────┘
   │                          │                           │                          │
   │ 1. Pilih Filter          │                           │                          │
   │    "Belum Dibaca"        │                           │                          │
   │─────────────────────────>│                           │                          │
   │                          │                           │                          │
   │                          │ 2. GET /pesan/admin/list  │                          │
   │                          │    ?is_read=false         │                          │
   │                          │──────────────────────────>│                          │
   │                          │                           │                          │
   │                          │                           │ 3. SELECT * FROM         │
   │                          │                           │    pesan_kontak          │
   │                          │                           │    WHERE is_read=false   │
   │                          │                           │─────────────────────────>│
   │                          │                           │                          │
   │                          │                           │  4. Filtered data        │
   │                          │                           │<─────────────────────────│
   │                          │                           │                          │
   │                          │  5. Response {items,      │                          │
   │                          │     total, unread_count}  │                          │
   │                          │<──────────────────────────│                          │
   │                          │                           │                          │
   │  6. Tampilkan Tabel      │                           │                          │
   │     Terfilter            │                           │                          │
   │<─────────────────────────│                           │                          │
   │                          │                           │                          │
```

**Keterangan:**
- Step 1-2: Admin pilih filter (Semua/Belum Dibaca/Sudah Dibaca)
- Step 3-4: Query database dengan filter
- Step 5-6: Tampilkan hasil filter

---

## Komponen Sistem

### Frontend
- **File**: `PesanMasuk.jsx`
- **Fungsi**: Tampilan tabel, modal, form balasan

### Backend API
- **Endpoints**:
  - `GET /pesan/admin/list` - Daftar pesan
  - `GET /pesan/admin/{id}` - Detail pesan
  - `POST /pesan/admin/{id}/balas` - Balas email
  - `PATCH /pesan/admin/{id}/toggle-read` - Toggle status
  - `DELETE /pesan/admin/{id}` - Hapus pesan

### Database
- **Tabel**: `pesan_kontak`
- **Kolom**: id, nama, email, pesan, is_read, created_at

### Email Service
- **SMTP**: smtp.gmail.com:587
- **Sender**: kuroroise@gmail.com

## Komponen Utama

### Frontend (PesanMasuk.jsx)
- Menampilkan tabel pesan dengan pagination
- Filter berdasarkan status baca
- Modal untuk detail pesan
- Form untuk membalas pesan
- Konfirmasi sebelum hapus

### Backend (routes.py)
- `GET /pesan/admin/list` - Ambil daftar pesan
- `GET /pesan/admin/{id}` - Detail pesan (auto mark as read)
- `POST /pesan/admin/{id}/balas` - Balas via email
- `PATCH /pesan/admin/{id}/toggle-read` - Toggle status baca
- `DELETE /pesan/admin/{id}` - Hapus pesan

### Database (pesan_kontak)
- `id` - Primary key
- `nama` - Nama pengirim
- `email` - Email pengirim
- `pesan` - Isi pesan
- `is_read` - Status baca (boolean)
- `created_at` - Waktu kirim

### Email Service
- SMTP: smtp.gmail.com:587
- Sender: kuroroise@gmail.com
- Template email dengan header dan footer
