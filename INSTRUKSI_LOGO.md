# 📝 Instruksi Menambahkan Logo Tut Wuri Handayani

## ✅ Yang Sudah Dilakukan:
- ✅ Navbar sudah diupdate untuk menampilkan logo Tut Wuri Handayani
- ✅ Logo akan muncul di sebelah kiri logo sekolah

## 📋 Yang Perlu Anda Lakukan:

### 1. Simpan Gambar Logo
1. **Download/Save** gambar logo Tut Wuri Handayani yang sudah Anda berikan
2. **Rename** file menjadi: `tut-wuri-handayani.png`
3. **Copy** file tersebut ke folder:
   ```
   c:\Users\Triah\OneDrive\Desktop\ppdb1\ppdb\frontend\public\
   ```

### 2. Struktur File Setelah Disimpan:
```
frontend/
└── public/
    ├── favicon.svg
    ├── icons.svg
    ├── logo-sekolah.png (existing)
    └── tut-wuri-handayani.png (NEW - yang perlu Anda tambahkan)
```

### 3. Verifikasi
Setelah file disimpan:
1. Refresh browser (Ctrl + F5)
2. Logo Tut Wuri Handayani akan muncul di navbar
3. Urutan logo: **Tut Wuri Handayani** → **Logo Sekolah** → **Nama Sekolah**

## 🎨 Tampilan Logo di Navbar:

```
┌─────────────────────────────────────────────────────────┐
│  [🏛️]  [🏫]  SDN 02 Simpang Kapuak                     │
│  Tut    Logo      Sekolah Dasar Negeri                  │
│  Wuri   Sekolah                                          │
└─────────────────────────────────────────────────────────┘
```

## 📐 Ukuran Logo:
- **Desktop**: 40px × 40px
- **Mobile**: 36px × 36px
- Format: PNG dengan background transparan (recommended)

## 💡 Tips:
- Pastikan gambar logo memiliki kualitas yang baik
- Gunakan PNG dengan background transparan untuk hasil terbaik
- Jika logo terlalu besar/kecil, bisa adjust ukuran di Navbar.jsx

## 🐛 Troubleshooting:

### Logo tidak muncul?
1. Pastikan nama file **persis**: `tut-wuri-handayani.png` (huruf kecil semua)
2. Pastikan file ada di folder `frontend/public/`
3. Refresh browser dengan Ctrl + F5 (hard refresh)
4. Cek console browser untuk error

### Logo terlalu besar/kecil?
Edit file `frontend/src/components/Navbar.jsx`, cari baris:
```jsx
className="w-[36px] h-[36px] md:w-[40px] md:h-[40px] object-contain"
```
Ubah angka sesuai kebutuhan.

## ✨ Selesai!
Setelah file logo disimpan, navbar akan menampilkan 2 logo dengan nama sekolah di tengah.
