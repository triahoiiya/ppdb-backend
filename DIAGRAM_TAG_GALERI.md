# 📊 Diagram Fitur Tag Galeri

## 🏗️ Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        FRONTEND                              │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────────┐         ┌──────────────────┐          │
│  │  Fasilitas.jsx   │         │ KelolaGaleri.jsx │          │
│  │   (Public)       │         │    (Admin)       │          │
│  ├──────────────────┤         ├──────────────────┤          │
│  │ - Filter Tags    │         │ - Kelola Tag     │          │
│  │ - Display Galeri │         │ - Upload Foto    │          │
│  │ - Click Filter   │         │ - CRUD Tag       │          │
│  └────────┬─────────┘         └────────┬─────────┘          │
│           │                            │                     │
│           └────────────┬───────────────┘                     │
│                        │                                     │
│                 ┌──────▼──────┐                              │
│                 │   api.js    │                              │
│                 │ (Services)  │                              │
│                 └──────┬──────┘                              │
└────────────────────────┼────────────────────────────────────┘
                         │ HTTP Request
                         │
┌────────────────────────▼────────────────────────────────────┐
│                       BACKEND                                │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│              ┌────────────────────────┐                      │
│              │  konten/routes.py      │                      │
│              │  (API Endpoints)       │                      │
│              ├────────────────────────┤                      │
│              │ GET    /tag-galeri     │                      │
│              │ POST   /tag-galeri     │                      │
│              │ PUT    /tag-galeri/:id │                      │
│              │ DELETE /tag-galeri/:id │                      │
│              └───────────┬────────────┘                      │
│                          │                                   │
│                          │ SQLAlchemy ORM                    │
│                          │                                   │
│              ┌───────────▼────────────┐                      │
│              │ konten_model.py        │                      │
│              │ (Models)               │                      │
│              ├────────────────────────┤                      │
│              │ class TagGaleri        │                      │
│              │ - id                   │                      │
│              │ - nama                 │                      │
│              │ - slug                 │                      │
│              │ - urutan               │                      │
│              │ - is_active            │                      │
│              └───────────┬────────────┘                      │
└──────────────────────────┼──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                      DATABASE                                │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌────────────────────────────────────────────────────┐     │
│  │  db_admin.tag_galeri                               │     │
│  ├────────────────────────────────────────────────────┤     │
│  │  id (PK)  │ nama        │ slug           │ urutan  │     │
│  ├───────────┼─────────────┼────────────────┼─────────┤     │
│  │  1        │ Lab         │ lab            │ 1       │     │
│  │  2        │ Ruang Komp. │ ruang-komputer │ 2       │     │
│  │  3        │ UKS         │ uks            │ 3       │     │
│  │  ...      │ ...         │ ...            │ ...     │     │
│  └────────────────────────────────────────────────────┘     │
│                                                               │
│  ┌────────────────────────────────────────────────────┐     │
│  │  db_admin.galeri_sekolah                           │     │
│  ├────────────────────────────────────────────────────┤     │
│  │  id  │ judul    │ image_url │ kategori │ urutan   │     │
│  ├──────┼──────────┼───────────┼──────────┼──────────┤     │
│  │  1   │ Lab Kom. │ /static/..│ lab      │ 0        │     │
│  │  2   │ Mushola  │ /static/..│ mushola  │ 0        │     │
│  │  ... │ ...      │ ...       │ ...      │ ...      │     │
│  └────────────────────────────────────────────────────┘     │
│                                                               │
│  Note: kategori di galeri_sekolah = slug di tag_galeri      │
└─────────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow Diagram

### 1. Admin Tambah Tag Baru

```
┌─────────┐     ┌──────────┐     ┌─────────┐     ┌──────────┐
│ Admin   │────▶│ Modal    │────▶│ API     │────▶│ Database │
│ Input   │     │ Form     │     │ POST    │     │ INSERT   │
└─────────┘     └──────────┘     └─────────┘     └──────────┘
    │                                                   │
    │              ┌────────────────────────────────────┘
    │              │
    ▼              ▼
┌─────────────────────────────┐
│ Tag muncul di:              │
│ 1. Daftar tag (modal)       │
│ 2. Filter (admin)           │
│ 3. Dropdown kategori        │
│ 4. Filter (public)          │
└─────────────────────────────┘
```

### 2. User Filter Foto di Halaman Fasilitas

```
┌─────────┐     ┌──────────┐     ┌─────────┐     ┌──────────┐
│ User    │────▶│ Click    │────▶│ Filter  │────▶│ Display  │
│ Browse  │     │ Tag      │     │ Logic   │     │ Filtered │
└─────────┘     └──────────┘     └─────────┘     └──────────┘
                     │
                     │ activeTab = tag.slug
                     │
                     ▼
              ┌──────────────┐
              │ galeri.filter│
              │ (kategori ==  │
              │  activeTab)  │
              └──────────────┘
```

### 3. Admin Upload Foto dengan Tag

```
┌─────────┐     ┌──────────┐     ┌─────────┐     ┌──────────┐
│ Admin   │────▶│ Select   │────▶│ API     │────▶│ Database │
│ Upload  │     │ Tag from │     │ POST    │     │ INSERT   │
│ Foto    │     │ Dropdown │     │ Galeri  │     │ Galeri   │
└─────────┘     └──────────┘     └─────────┘     └──────────┘
                     │
                     │ kategori = tag.slug
                     │
                     ▼
              ┌──────────────┐
              │ Foto tersimpan│
              │ dengan kategori│
              │ = slug tag    │
              └──────────────┘
```

## 🎨 UI Flow Diagram

### Admin - Kelola Tag

```
┌─────────────────────────────────────────────────────────┐
│                  Galeri Sekolah Page                    │
├─────────────────────────────────────────────────────────┤
│  [← Kembali]  Galeri Sekolah                            │
│                                          [🏷️ Kelola Tag] │
│                                          [+ Upload Foto] │
├─────────────────────────────────────────────────────────┤
│  [Semua] [Lab] [Ruang Komputer] [UKS] [Perpustakaan]   │
│                                                          │
│  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐       │
│  │ Foto 1 │  │ Foto 2 │  │ Foto 3 │  │ Foto 4 │       │
│  └────────┘  └────────┘  └────────┘  └────────┘       │
└─────────────────────────────────────────────────────────┘
                           │
                           │ Click "🏷️ Kelola Tag"
                           ▼
┌─────────────────────────────────────────────────────────┐
│                  🏷️ Kelola Tag Galeri                   │
├─────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────┐   │
│  │ Tambah Tag Baru                                 │   │
│  │ [Nama Tag_______] [Urutan__] [Tambah]          │   │
│  └─────────────────────────────────────────────────┘   │
│                                                          │
│  Daftar Tag (7)                                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │ Lab                                             │   │
│  │ Slug: lab • Urutan: 1          [Edit] [Hapus]  │   │
│  ├─────────────────────────────────────────────────┤   │
│  │ Ruang Komputer                                  │   │
│  │ Slug: ruang-komputer • Urutan: 2 [Edit] [Hapus]│   │
│  ├─────────────────────────────────────────────────┤   │
│  │ ...                                             │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

### Public - Halaman Fasilitas

```
┌─────────────────────────────────────────────────────────┐
│                      Fasilitas                          │
│         Fasilitas lengkap dan modern untuk              │
│            mendukung proses belajar mengajar            │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  [Semua] [Lab] [Ruang Komputer] [UKS] [Perpustakaan]   │
│  [Mushola] [Kantin] [Ruang Kelas]                       │
│                                                          │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐        │
│  │            │  │            │  │            │        │
│  │  Foto 1    │  │  Foto 2    │  │  Foto 3    │        │
│  │            │  │            │  │            │        │
│  ├────────────┤  ├────────────┤  ├────────────┤        │
│  │ Lab Komp.  │  │ Mushola    │  │ UKS        │        │
│  │ [lab]      │  │ [mushola]  │  │ [uks]      │        │
│  └────────────┘  └────────────┘  └────────────┘        │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

## 🔐 Security Flow

```
┌─────────────┐
│ User Action │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│ Is Admin Route? │
└──────┬──────────┘
       │
       ├─── YES ──▶ ┌──────────────┐
       │            │ Check Token  │
       │            └──────┬───────┘
       │                   │
       │                   ├─── Valid ──▶ ✅ Allow
       │                   │
       │                   └─── Invalid ─▶ ❌ Redirect to Login
       │
       └─── NO ───▶ ✅ Allow (Public Route)
```

## 📊 State Management

### KelolaGaleri.jsx State:

```javascript
{
  galeri: [],           // Array of galeri items
  tags: [],             // Array of tag items
  loading: true,        // Loading state
  filterKat: '',        // Active filter
  showModal: false,     // Upload foto modal
  showTagModal: false,  // Kelola tag modal
  form: {               // Upload foto form
    judul: '',
    deskripsi: '',
    kategori: 'umum',
    urutan: 0
  },
  tagForm: {            // Tag form
    nama: '',
    urutan: 0
  },
  editingTag: null,     // Tag being edited
  foto: null,           // Selected file
  fotoPreview: null,    // Preview URL
  saving: false         // Saving state
}
```

### Fasilitas.jsx State:

```javascript
{
  galeri: [],           // Array of galeri items
  tags: [],             // Array of tag items
  activeTab: '',        // Active filter tab
  loading: true         // Loading state
}
```

## 🎯 Component Hierarchy

```
App
├── Navbar
├── Routes
    ├── /fasilitas
    │   └── Fasilitas.jsx
    │       ├── Navbar
    │       ├── Hero Header
    │       ├── Filter Tabs (Dynamic from tags)
    │       └── Galeri Grid
    │
    └── /dashboard/galeri (Admin)
        └── KelolaGaleri.jsx
            ├── Header
            │   ├── Back Button
            │   ├── Title
            │   ├── [🏷️ Kelola Tag] Button
            │   └── [+ Upload Foto] Button
            ├── Filter Tabs (Dynamic from tags)
            ├── Galeri Grid
            ├── Modal Upload Foto
            │   ├── File Input
            │   ├── Judul Input
            │   ├── Kategori Dropdown (Dynamic from tags)
            │   └── Urutan Input
            └── Modal Kelola Tag
                ├── Form Tambah/Edit Tag
                │   ├── Nama Input
                │   ├── Urutan Input
                │   └── Submit Button
                └── Daftar Tag
                    └── Tag Item (foreach)
                        ├── Nama & Info
                        ├── [Edit] Button
                        └── [Hapus] Button
```

---

**Note**: Diagram ini menunjukkan alur kerja dan struktur fitur Tag Galeri secara visual untuk memudahkan pemahaman dan maintenance.
