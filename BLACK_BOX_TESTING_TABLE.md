# Black Box Testing - Sistem PPDB

## Informasi Dokumen
- **Nama Sistem**: Sistem Penerimaan Peserta Didik Baru (PPDB)
- **Tanggal**: 25 Mei 2026
- **Versi**: 1.0
- **Metode Testing**: Black Box Testing

---

## 1. FITUR AUTENTIKASI

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 1 | Login dengan kredensial valid | Admin memasukkan username "admin" dan password "admin123", lalu klik tombol Login | Sistem berhasil login dan redirect ke halaman dashboard | | |
| 2 | Login dengan username salah | Admin memasukkan username "adminxxx" dan password "admin123", lalu klik tombol Login | Sistem menampilkan pesan error "Username atau password salah" | | |
| 3 | Login dengan password salah | Admin memasukkan username "admin" dan password "salah123", lalu klik tombol Login | Sistem menampilkan pesan error "Username atau password salah" | | |
| 4 | Login dengan field kosong | Admin tidak mengisi username dan password, lalu klik tombol Login | Sistem menampilkan validasi "Field wajib diisi" | | |
| 5 | Login dengan username kosong | Admin hanya mengisi password "admin123", username kosong, lalu klik tombol Login | Sistem menampilkan validasi "Username wajib diisi" | | |
| 6 | Login dengan password kosong | Admin hanya mengisi username "admin", password kosong, lalu klik tombol Login | Sistem menampilkan validasi "Password wajib diisi" | | |
| 7 | Logout dari dashboard | Admin klik tombol logout di dashboard | Sistem berhasil logout, redirect ke halaman login, token dihapus dari localStorage | | |
| 8 | Akses dashboard setelah logout | Admin membuka URL /dashboard setelah logout | Sistem redirect ke halaman login | | |
| 9 | Akses halaman admin tanpa login | User membuka URL /dashboard tanpa login terlebih dahulu | Sistem redirect ke halaman login | | |
| 10 | Token expired | Admin menunggu hingga token expired, lalu akses API | Sistem redirect ke halaman login dengan pesan session expired | | |

---

## 2. FITUR PENDAFTARAN SISWA

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 11 | Cek jadwal pendaftaran ditutup | User membuka halaman pendaftaran saat is_open = false | Sistem menampilkan pesan "Pendaftaran Sedang Ditutup" dengan tanggal pembukaan, formulir tidak muncul | | |
| 12 | Cek jadwal pendaftaran dibuka | User membuka halaman pendaftaran saat is_open = true | Sistem menampilkan formulir pendaftaran 4 step | | |
| 13 | Tombol kembali ke beranda | User klik tombol "Kembali ke Beranda" saat pendaftaran ditutup | Sistem redirect ke halaman beranda | | |
| 14 | Input data siswa lengkap | User mengisi semua field step 1 dengan data valid: Nama "Ahmad Rizki", NIK "3201012005010001", NISN "0012345678", dll, lalu klik Next | Sistem berhasil validasi dan pindah ke step 2 | | |
| 15 | Input dengan field kosong | User mengosongkan field nama di step 1, lalu klik Next | Sistem menampilkan validasi "Field wajib diisi" | | |
| 16 | Input NIK tidak valid | User mengisi NIK dengan "123456" (kurang dari 16 digit), lalu klik Next | Sistem menampilkan validasi "NIK harus 16 digit" | | |
| 17 | Input NISN tidak valid | User mengisi NISN dengan "12345" (kurang dari 10 digit), lalu klik Next | Sistem menampilkan validasi "NISN harus 10 digit" | | |
| 18 | Input email tidak valid | User mengisi email dengan "emailsalah" (tanpa @), lalu klik Next | Sistem menampilkan validasi "Format email tidak valid" | | |
| 19 | Input nomor HP tidak valid | User mengisi nomor HP dengan "08123abc456" (mengandung huruf), lalu klik Next | Sistem menampilkan validasi "Nomor HP hanya boleh angka" | | |
| 20 | Input data orang tua lengkap | User mengisi semua field step 2: Nama Ayah "Budi Santoso", Nama Ibu "Siti Aminah", dll, lalu klik Next | Sistem berhasil validasi dan pindah ke step 3 | | |
| 21 | Input data orang tua kosong | User mengosongkan field Nama Ayah di step 2, lalu klik Next | Sistem menampilkan validasi "Field wajib diisi" | | |
| 22 | Tombol kembali step 2 | User klik tombol "Kembali" di step 2 | Sistem kembali ke step 1 dengan data tersimpan | | |
| 23 | Input alamat lengkap | User mengisi semua field step 3: Alamat "Jl. Merdeka No. 10", Kota "Jakarta", dll, lalu klik Next | Sistem berhasil validasi dan pindah ke step 4 | | |
| 24 | Input alamat kosong | User mengosongkan field alamat di step 3, lalu klik Next | Sistem menampilkan validasi "Field wajib diisi" | | |
| 25 | Tombol kembali step 3 | User klik tombol "Kembali" di step 3 | Sistem kembali ke step 2 dengan data tersimpan | | |
| 26 | Upload dokumen valid | User upload file PDF "ijazah.pdf" ukuran < 2MB di step 4 | File berhasil diupload, preview muncul | | |
| 27 | Upload file terlalu besar | User upload file PDF ukuran 5MB di step 4 | Sistem menampilkan error "File maksimal 2MB" | | |
| 28 | Upload file format salah | User upload file DOCX di step 4 | Sistem menampilkan error "Format file tidak valid, hanya PDF/JPG" | | |
| 29 | Submit pendaftaran lengkap | User mengisi semua step dengan benar, lalu klik tombol "Daftar" di step 4 | Pendaftaran berhasil disimpan, muncul nomor pendaftaran, redirect ke halaman sukses | | |
| 30 | Tombol kembali step 4 | User klik tombol "Kembali" di step 4 | Sistem kembali ke step 3 dengan data tersimpan | | |

---

## 3. FITUR KELOLA TAG GALERI

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 31 | Tampilkan semua tag | Admin membuka modal "Kelola Tag" di halaman Galeri Sekolah | Sistem menampilkan daftar semua tag yang aktif dengan nama, slug, dan urutan | | |
| 32 | Tampilkan tag kosong | Admin membuka modal "Kelola Tag" saat belum ada tag di database | Sistem menampilkan pesan "Belum ada tag. Tambahkan tag pertama di atas." | | |
| 33 | Tambah tag dengan nama valid | Admin mengisi nama tag "Lab Komputer", urutan "1", lalu klik tombol "Tambah" | Tag berhasil ditambahkan dengan slug "lab-komputer", muncul di daftar tag | | |
| 34 | Tambah tag dengan nama kosong | Admin mengosongkan field nama tag, lalu klik tombol "Tambah" | Sistem menampilkan validasi "Nama tag wajib diisi" | | |
| 35 | Tambah tag duplikat | Admin mengisi nama tag "Lab Komputer" yang sudah ada, lalu klik "Tambah" | Sistem menampilkan error "Tag dengan nama serupa sudah ada" | | |
| 36 | Tambah tag dengan karakter khusus | Admin mengisi nama tag "Lab & Komputer!", lalu klik "Tambah" | Tag berhasil ditambahkan dengan slug "lab-komputer" (karakter khusus dihapus) | | |
| 37 | Tambah tag dengan spasi | Admin mengisi nama tag "Ruang Kelas", lalu klik "Tambah" | Tag berhasil ditambahkan dengan slug "ruang-kelas" (spasi jadi dash) | | |
| 38 | Edit nama tag | Admin klik tombol "Edit" pada tag, ubah nama jadi "Lab Bahasa", lalu klik "Update" | Tag berhasil diupdate dengan slug baru "lab-bahasa" | | |
| 39 | Edit urutan tag | Admin klik tombol "Edit" pada tag, ubah urutan jadi "5", lalu klik "Update" | Urutan tag berhasil diupdate, posisi tag berubah sesuai urutan | | |
| 40 | Edit tag dengan nama kosong | Admin klik "Edit", kosongkan nama tag, lalu klik "Update" | Sistem menampilkan validasi "Nama tag wajib diisi" | | |
| 41 | Edit tag dengan nama duplikat | Admin klik "Edit", ubah nama jadi nama tag lain yang sudah ada, lalu klik "Update" | Sistem menampilkan error "Tag dengan nama serupa sudah ada" | | |
| 42 | Batal edit tag | Admin klik "Edit" pada tag, lalu klik tombol "Batal edit" | Form kembali ke mode tambah, data form dikosongkan | | |
| 43 | Hapus tag | Admin klik tombol "Hapus" pada tag, lalu klik "OK" di konfirmasi | Tag berhasil dihapus dari daftar, tidak muncul lagi | | |
| 44 | Batal hapus tag | Admin klik tombol "Hapus" pada tag, lalu klik "Batal" di konfirmasi | Tag tidak dihapus, tetap muncul di daftar | | |
| 45 | Hapus tag yang digunakan foto | Admin menghapus tag yang sudah dipakai di galeri, lalu klik "OK" | Tag berhasil dihapus, foto dengan tag tersebut tidak terhapus | | |

---

## 4. FITUR GALERI SEKOLAH (ADMIN)

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 46 | Tampilkan semua foto | Admin membuka halaman Galeri Sekolah | Sistem menampilkan semua foto yang aktif dalam grid layout | | |
| 47 | Tampilkan galeri kosong | Admin membuka halaman Galeri saat belum ada foto | Sistem menampilkan pesan "Belum ada foto" dengan tombol "Upload Foto Pertama" | | |
| 48 | Filter foto berdasarkan tag | Admin klik tombol tag "Lab" | Sistem hanya menampilkan foto dengan kategori "lab" | | |
| 49 | Filter semua foto | Admin klik tombol "Semua" | Sistem menampilkan semua foto tanpa filter | | |
| 50 | Upload foto valid | Admin klik "Upload Foto", isi judul "Lab Komputer", pilih kategori "Lab", upload foto.jpg, lalu klik "Upload" | Foto berhasil diupload, muncul di galeri dengan kategori "lab" | | |
| 51 | Upload tanpa foto | Admin klik "Upload Foto", isi judul, tapi tidak pilih foto, lalu klik "Upload" | Sistem menampilkan error "Pilih foto terlebih dahulu" | | |
| 52 | Upload tanpa judul | Admin klik "Upload Foto", pilih foto, tapi tidak isi judul, lalu klik "Upload" | Sistem menampilkan validasi "Judul wajib diisi" | | |
| 53 | Upload file terlalu besar | Admin upload foto ukuran 10MB | Sistem menampilkan error "File maksimal 5MB" | | |
| 54 | Upload file format salah | Admin upload file PDF di galeri | Sistem menampilkan error "Format file tidak valid, hanya JPG/PNG/WebP" | | |
| 55 | Upload dengan kategori dinamis | Admin pilih kategori "Lab" dari dropdown (tag dari database) | Foto tersimpan dengan kategori "lab" sesuai slug tag | | |
| 56 | Preview foto sebelum upload | Admin pilih foto di form upload | Sistem menampilkan preview foto di modal | | |
| 57 | Batal upload | Admin klik "Upload Foto", isi form, lalu klik "Batal" | Modal tertutup, foto tidak diupload, form direset | | |
| 58 | Hapus foto | Admin klik tombol hapus (×) pada foto, lalu klik "OK" di konfirmasi | Foto berhasil dihapus dari galeri dan database | | |
| 59 | Batal hapus foto | Admin klik tombol hapus (×) pada foto, lalu klik "Batal" di konfirmasi | Foto tidak dihapus, tetap muncul di galeri | | |

---

## 5. FITUR HALAMAN FASILITAS (PUBLIC)

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 60 | Tampilkan semua foto fasilitas | User membuka halaman Fasilitas | Sistem menampilkan semua foto dari galeri sekolah dalam grid layout | | |
| 61 | Tampilkan fasilitas kosong | User membuka halaman Fasilitas saat belum ada foto | Sistem menampilkan pesan "Belum ada foto fasilitas." | | |
| 62 | Loading state | User membuka halaman Fasilitas, amati saat fetch data | Sistem menampilkan loading "Memuat data..." sebelum foto muncul | | |
| 63 | Klik tombol "Semua" | User klik tombol "Semua" di filter | Sistem menampilkan semua foto, tombol "Semua" berwarna biru (aktif) | | |
| 64 | Filter berdasarkan tag "Lab" | User klik tombol "Lab" di filter | Sistem hanya menampilkan foto dengan kategori "lab", tombol "Lab" aktif | | |
| 65 | Filter berdasarkan tag "Perpustakaan" | User klik tombol "Perpustakaan" di filter | Sistem hanya menampilkan foto dengan kategori "perpustakaan" | | |
| 66 | Filter berdasarkan tag "Ruang Kelas" | User klik tombol "Ruang Kelas" di filter | Sistem hanya menampilkan foto dengan kategori "ruang-kelas" | | |
| 67 | Filter berdasarkan tag "Kantin" | User klik tombol "Kantin" di filter | Sistem hanya menampilkan foto dengan kategori "kantin" | | |
| 68 | Filter tag tanpa foto | User klik tag "UKS" yang belum ada fotonya | Sistem menampilkan pesan "Belum ada foto fasilitas." | | |
| 69 | Kembali ke "Semua" setelah filter | User klik tag tertentu, lalu klik "Semua" | Sistem menampilkan semua foto kembali | | |
| 70 | Tag dinamis dari database | User melihat tombol filter di halaman | Tombol filter sesuai dengan tag yang ada di database (bukan hardcoded) | | |
| 71 | Tampilan card foto | User melihat card foto di halaman | Card menampilkan foto, judul, deskripsi, dan badge kategori | | |
| 72 | Hover effect pada card | User hover mouse ke card foto | Card terangkat sedikit, foto zoom in dengan animasi smooth | | |
| 73 | Foto tanpa image_url | User melihat foto yang gagal load | Sistem menampilkan placeholder icon (SVG) | | |
| 74 | Responsive layout mobile | User membuka halaman di mobile (375px) | Layout grid berubah jadi 1 kolom, tombol filter wrap dengan baik | | |

---

## 6. FITUR KELOLA GURU

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 75 | Tampilkan semua guru | Admin membuka halaman Kelola Guru | Sistem menampilkan daftar semua guru yang aktif dengan foto, nama, dan jabatan | | |
| 76 | Tampilkan guru kosong | Admin membuka halaman saat belum ada data guru | Sistem menampilkan pesan "Belum ada data guru" | | |
| 77 | Urutan guru | Admin melihat urutan tampilan guru | Guru tampil sesuai urutan yang diset (urutan ascending) | | |
| 78 | Tambah guru dengan data lengkap | Admin klik "Tambah Guru", isi nama "Budi Santoso, S.Pd", jabatan "Kepala Sekolah", upload foto, lalu klik "Simpan" | Guru berhasil ditambahkan, muncul di daftar dengan foto | | |
| 79 | Tambah guru tanpa nama | Admin klik "Tambah Guru", kosongkan nama, isi jabatan, lalu klik "Simpan" | Sistem menampilkan validasi "Nama wajib diisi" | | |
| 80 | Tambah guru tanpa jabatan | Admin klik "Tambah Guru", isi nama, kosongkan jabatan, lalu klik "Simpan" | Sistem menampilkan validasi "Jabatan wajib diisi" | | |
| 81 | Tambah guru tanpa foto | Admin klik "Tambah Guru", isi nama dan jabatan, tidak upload foto, lalu klik "Simpan" | Guru berhasil ditambahkan tanpa foto (foto default atau kosong) | | |
| 82 | Upload foto format salah | Admin upload file PDF saat tambah guru | Sistem menampilkan error "Format file tidak valid, hanya JPG/PNG" | | |
| 83 | Set urutan guru | Admin isi urutan "1" saat tambah guru | Guru tampil di posisi pertama sesuai urutan | | |
| 84 | Edit nama guru | Admin klik "Edit" pada guru, ubah nama jadi "Ahmad Rizki, S.Pd", lalu klik "Update" | Data guru berhasil diupdate dengan nama baru | | |
| 85 | Edit jabatan guru | Admin klik "Edit" pada guru, ubah jabatan jadi "Wakil Kepala Sekolah", lalu klik "Update" | Data guru berhasil diupdate dengan jabatan baru | | |
| 86 | Edit foto guru | Admin klik "Edit" pada guru, upload foto baru, lalu klik "Update" | Foto guru berhasil diupdate, foto lama terhapus | | |
| 87 | Edit tanpa ubah foto | Admin klik "Edit" pada guru, ubah nama saja tanpa upload foto baru, lalu klik "Update" | Data guru diupdate, foto lama tetap digunakan | | |
| 88 | Edit dengan nama kosong | Admin klik "Edit" pada guru, kosongkan nama, lalu klik "Update" | Sistem menampilkan validasi "Nama wajib diisi" | | |
| 89 | Hapus guru | Admin klik tombol "Hapus" pada guru, lalu klik "OK" di konfirmasi | Guru berhasil dihapus dari daftar, foto terhapus dari server | | |
| 90 | Batal hapus guru | Admin klik tombol "Hapus" pada guru, lalu klik "Batal" di konfirmasi | Guru tidak dihapus, tetap muncul di daftar | | |

---

## 7. FITUR KELOLA EKSTRAKURIKULER

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 91 | Tampilkan semua ekstrakurikuler | Admin membuka halaman Kelola Ekstrakurikuler | Sistem menampilkan daftar semua ekstrakurikuler yang aktif | | |
| 92 | Tampilkan ekstrakurikuler kosong | Admin membuka halaman saat belum ada data | Sistem menampilkan pesan "Belum ada ekstrakurikuler" | | |
| 93 | Urutan ekstrakurikuler | Admin melihat urutan tampilan | Ekstrakurikuler tampil sesuai urutan yang diset | | |
| 94 | Tambah ekstrakurikuler lengkap | Admin klik "Tambah", isi nama "Pramuka", deskripsi "Kegiatan kepramukaan", upload foto, lalu klik "Simpan" | Ekstrakurikuler berhasil ditambahkan dengan foto | | |
| 95 | Tambah tanpa nama | Admin klik "Tambah", kosongkan nama, lalu klik "Simpan" | Sistem menampilkan validasi "Nama wajib diisi" | | |
| 96 | Tambah tanpa deskripsi | Admin klik "Tambah", isi nama, kosongkan deskripsi, lalu klik "Simpan" | Ekstrakurikuler berhasil ditambahkan tanpa deskripsi | | |
| 97 | Tambah tanpa foto | Admin klik "Tambah", isi nama dan deskripsi, tidak upload foto, lalu klik "Simpan" | Ekstrakurikuler berhasil ditambahkan tanpa foto | | |
| 98 | Upload foto format salah | Admin upload file DOCX saat tambah ekstrakurikuler | Sistem menampilkan error "Format file tidak valid" | | |
| 99 | Edit nama ekstrakurikuler | Admin klik "Edit", ubah nama jadi "Pramuka Penggalang", lalu klik "Update" | Data berhasil diupdate dengan nama baru | | |
| 100 | Edit deskripsi | Admin klik "Edit", ubah deskripsi, lalu klik "Update" | Data berhasil diupdate dengan deskripsi baru | | |
| 101 | Edit foto | Admin klik "Edit", upload foto baru, lalu klik "Update" | Foto berhasil diupdate, foto lama terhapus | | |
| 102 | Edit tanpa ubah foto | Admin klik "Edit", ubah nama saja, lalu klik "Update" | Data diupdate, foto lama tetap digunakan | | |
| 103 | Hapus ekstrakurikuler | Admin klik "Hapus", lalu klik "OK" di konfirmasi | Ekstrakurikuler berhasil dihapus dari daftar | | |
| 104 | Batal hapus | Admin klik "Hapus", lalu klik "Batal" di konfirmasi | Ekstrakurikuler tidak dihapus | | |

---

## 8. FITUR KELOLA KONTEN

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 105 | Update teks hero | Admin membuka halaman Kelola Konten, edit teks hero section jadi "Selamat Datang di PPDB 2024/2025", lalu klik "Simpan" | Teks hero berhasil diupdate, muncul di halaman beranda | | |
| 106 | Upload gambar hero | Admin upload gambar hero.jpg di form hero section, lalu klik "Simpan" | Gambar hero berhasil diupload, muncul di halaman beranda | | |
| 107 | Update tanpa gambar | Admin edit teks hero tanpa upload gambar baru, lalu klik "Simpan" | Teks diupdate, gambar lama tetap digunakan | | |
| 108 | Update profil sekolah | Admin edit teks profil sekolah jadi "SMP Negeri 1 Jakarta adalah...", lalu klik "Simpan" | Profil sekolah berhasil diupdate | | |
| 109 | Upload logo sekolah | Admin upload logo.png di form profil sekolah, lalu klik "Simpan" | Logo sekolah berhasil diupload | | |
| 110 | Update visi | Admin edit teks visi jadi "Menjadi sekolah unggulan...", lalu klik "Simpan" | Visi berhasil diupdate | | |
| 111 | Update misi | Admin edit teks misi jadi "1. Meningkatkan kualitas...", lalu klik "Simpan" | Misi berhasil diupdate | | |

---

## 9. FITUR DASHBOARD ADMIN

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 112 | Tampilkan statistik | Admin membuka dashboard | Sistem menampilkan card statistik: Total Pendaftar, Diterima, Ditolak, Pending | | |
| 113 | Angka statistik akurat | Admin cek angka statistik dengan data di database | Angka statistik sesuai dengan jumlah data di database | | |
| 114 | Real-time update statistik | Admin tambah pendaftar baru, lalu refresh dashboard | Angka statistik terupdate sesuai data terbaru | | |
| 115 | Tampilkan daftar pendaftar | Admin melihat tabel pendaftar di dashboard | Sistem menampilkan tabel dengan kolom: No, Nama, NIK, Status, Aksi | | |
| 116 | Pagination | Admin klik tombol "Next" atau "Previous" di tabel | Data berpindah halaman, menampilkan data berikutnya/sebelumnya | | |
| 117 | Search pendaftar | Admin input "Ahmad" di search box, lalu tekan Enter | Sistem menampilkan pendaftar dengan nama mengandung "Ahmad" | | |
| 118 | Filter berdasarkan status | Admin pilih filter status "Diterima" | Sistem hanya menampilkan pendaftar dengan status "Diterima" | | |
| 119 | Lihat detail pendaftar | Admin klik tombol "Detail" pada pendaftar | Sistem menampilkan modal dengan data lengkap pendaftar (4 step) | | |
| 120 | Lihat dokumen pendaftar | Admin klik link dokumen di modal detail | Dokumen terbuka di tab baru dalam format PDF | | |
| 121 | Ubah status ke "Diterima" | Admin pilih status "Diterima" pada pendaftar, lalu klik "OK" di konfirmasi | Status berhasil diupdate jadi "Diterima", statistik terupdate | | |
| 122 | Ubah status ke "Ditolak" | Admin pilih status "Ditolak" pada pendaftar, lalu klik "OK" di konfirmasi | Status berhasil diupdate jadi "Ditolak", statistik terupdate | | |
| 123 | Batal ubah status | Admin pilih status baru, lalu klik "Batal" di konfirmasi | Status tidak berubah, tetap seperti semula | | |

---

## 10. FITUR CEK HASIL

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 124 | Cek dengan nomor valid | User input nomor pendaftaran "PPDB2024001" yang terdaftar, lalu klik "Cek Hasil" | Sistem menampilkan hasil: Nama siswa, Status, Pesan sesuai status | | |
| 125 | Cek dengan nomor tidak terdaftar | User input nomor "PPDB9999999" yang tidak ada, lalu klik "Cek Hasil" | Sistem menampilkan pesan "Nomor pendaftaran tidak ditemukan" | | |
| 126 | Cek dengan field kosong | User tidak mengisi nomor pendaftaran, lalu klik "Cek Hasil" | Sistem menampilkan validasi "Nomor pendaftaran wajib diisi" | | |
| 127 | Cek status "Diterima" | User input nomor dengan status "Diterima", lalu klik "Cek Hasil" | Sistem menampilkan badge hijau "Diterima" dengan pesan "Selamat! Anda diterima..." | | |
| 128 | Cek status "Ditolak" | User input nomor dengan status "Ditolak", lalu klik "Cek Hasil" | Sistem menampilkan badge merah "Ditolak" dengan pesan "Mohon maaf..." | | |
| 129 | Cek status "Pending" | User input nomor dengan status "Pending", lalu klik "Cek Hasil" | Sistem menampilkan badge kuning "Menunggu" dengan pesan "Hasil sedang diproses..." | | |

---

## 11. FITUR NAVIGASI & UI

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 130 | Tampilan logo navbar | User membuka halaman beranda, lihat navbar | Logo Tut Wuri Handayani muncul di navbar dengan ukuran 45px × 45px | | |
| 131 | Logo fallback | User hapus file logo dari folder public, lalu refresh halaman | Sistem menampilkan placeholder emoji 🏛️ sebagai fallback | | |
| 132 | Menu navigasi Beranda | User klik menu "Beranda" di navbar | Sistem redirect ke halaman beranda (/) | | |
| 133 | Menu navigasi Profil | User klik menu "Profil" di navbar | Sistem redirect ke halaman profil (/profil) | | |
| 134 | Menu navigasi Fasilitas | User klik menu "Fasilitas" di navbar | Sistem redirect ke halaman fasilitas (/fasilitas) | | |
| 135 | Responsive navbar mobile | User buka halaman di mobile (375px), lihat navbar | Navbar berubah jadi hamburger menu, menu collapse | | |
| 136 | Active menu | User berada di halaman Fasilitas, lihat navbar | Menu "Fasilitas" ditandai dengan warna berbeda (active state) | | |
| 137 | Tampilan footer | User scroll ke bawah halaman, lihat footer | Footer muncul dengan informasi sekolah, alamat, kontak | | |
| 138 | Link footer | User klik link di footer (misal: link sosial media) | Link berfungsi, membuka halaman baru | | |

---

## 12. FITUR RESPONSIVENESS

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 139 | Tampilan desktop 1920px | User buka halaman di layar 1920px | Layout rapi, tidak ada overflow, semua elemen proporsional | | |
| 140 | Tampilan laptop 1366px | User buka halaman di layar 1366px | Layout menyesuaikan dengan baik, tidak ada elemen terpotong | | |
| 141 | Tampilan tablet 768px | User buka halaman di tablet 768px | Grid berubah jadi 2 kolom, navbar tetap accessible | | |
| 142 | Navbar tablet | User lihat navbar di tablet 768px | Navbar responsive, menu tetap mudah diklik | | |
| 143 | Tampilan mobile 375px | User buka halaman di mobile 375px | Grid berubah jadi 1 kolom, semua elemen stack vertikal | | |
| 144 | Navbar mobile | User lihat navbar di mobile 375px | Hamburger menu muncul, menu collapse dengan baik | | |
| 145 | Form mobile | User isi formulir pendaftaran di mobile | Form mudah diisi, input tidak terlalu kecil, tidak ada overflow | | |
| 146 | Button mobile | User klik button di mobile | Button mudah diklik, ukuran cukup besar (min 44px × 44px) | | |

---

## 13. FITUR PERFORMANCE & SECURITY

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 147 | Loading time halaman | User buka halaman beranda, ukur waktu load | Halaman load dalam waktu < 3 detik | | |
| 148 | Upload file besar | User upload foto 5MB di galeri | Upload berhasil dalam waktu wajar (< 10 detik) | | |
| 149 | Fetch data banyak | User buka galeri dengan 100+ foto | Data load dengan smooth, tidak lag, ada loading indicator | | |
| 150 | Pagination performance | User navigasi antar halaman di tabel pendaftar | Perpindahan halaman cepat (< 1 detik) | | |
| 151 | SQL Injection | User input `' OR '1'='1` di form login | Input di-escape, tidak terjadi SQL injection, login gagal | | |
| 152 | XSS Attack | User input `<script>alert('XSS')</script>` di form | Script tidak dieksekusi, ditampilkan sebagai text biasa | | |
| 153 | File upload security | User upload file virus.exe di galeri | File ditolak, hanya terima format gambar (JPG/PNG/WebP) | | |
| 154 | Token validation | User akses API tanpa token (via Postman) | API return 401 Unauthorized | | |
| 155 | Token expired | User akses API dengan token expired | Sistem redirect ke login dengan pesan session expired | | |
| 156 | CORS policy | User akses API dari domain lain (cross-origin) | CORS policy diterapkan, request ditolak jika origin tidak diizinkan | | |

---

## 14. FITUR ERROR HANDLING

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 157 | Backend offline | User matikan backend, lalu akses halaman dashboard | Sistem menampilkan pesan error yang informatif "Tidak dapat terhubung ke server" | | |
| 158 | Timeout request | User simulasi request yang lama (> 30 detik) | Sistem menampilkan pesan timeout "Request timeout, silakan coba lagi" | | |
| 159 | Network slow | User simulasi koneksi lambat (throttling) | Loading indicator muncul, user tahu sistem sedang loading | | |
| 160 | Field required | User submit form dengan field kosong | Sistem menampilkan pesan validasi yang jelas "Field [nama field] wajib diisi" | | |
| 161 | Format error | User input email salah atau nomor salah | Sistem menampilkan pesan "Format [field] tidak valid" | | |
| 162 | File size error | User upload file terlalu besar | Sistem menampilkan pesan "Ukuran file maksimal [X]MB" | | |
| 163 | 500 Internal Server Error | User trigger error di backend (misal: database down) | Sistem menampilkan pesan error yang user-friendly "Terjadi kesalahan server, silakan coba lagi" | | |
| 164 | 404 Not Found | User akses endpoint yang tidak ada | Sistem menampilkan halaman 404 "Halaman tidak ditemukan" | | |
| 165 | 403 Forbidden | User akses resource tanpa permission | Sistem menampilkan pesan "Akses ditolak, Anda tidak memiliki izin" | | |

---

## 15. FITUR BROWSER COMPATIBILITY

| No. | Fungsi | Langkah Pengujian | Hasil yang Diharapkan | Hasil yang Diperoleh | Hasil |
|-----|--------|-------------------|----------------------|---------------------|-------|
| 166 | Tampilan di Chrome | User buka sistem di Chrome (latest version) | Semua fitur berfungsi normal, tampilan sesuai desain | | |
| 167 | Upload file di Chrome | User upload foto di Chrome | Upload berhasil tanpa error | | |
| 168 | Tampilan di Firefox | User buka sistem di Firefox (latest version) | Semua fitur berfungsi normal, tampilan sesuai desain | | |
| 169 | Upload file di Firefox | User upload foto di Firefox | Upload berhasil tanpa error | | |
| 170 | Tampilan di Safari | User buka sistem di Safari (latest version) | Semua fitur berfungsi normal, tampilan sesuai desain | | |
| 171 | Upload file di Safari | User upload foto di Safari | Upload berhasil tanpa error | | |
| 172 | Tampilan di Edge | User buka sistem di Edge (latest version) | Semua fitur berfungsi normal, tampilan sesuai desain | | |
| 173 | Upload file di Edge | User upload foto di Edge | Upload berhasil tanpa error | | |

---

## REKAPITULASI HASIL TESTING

| No. | Kategori | Total Test Case | Berhasil | Gagal | Persentase |
|-----|----------|----------------|----------|-------|------------|
| 1 | Autentikasi | 10 | | | % |
| 2 | Pendaftaran Siswa | 20 | | | % |
| 3 | Kelola Tag Galeri | 15 | | | % |
| 4 | Galeri Sekolah | 14 | | | % |
| 5 | Halaman Fasilitas | 15 | | | % |
| 6 | Kelola Guru | 16 | | | % |
| 7 | Kelola Ekstrakurikuler | 14 | | | % |
| 8 | Kelola Konten | 7 | | | % |
| 9 | Dashboard Admin | 12 | | | % |
| 10 | Cek Hasil | 6 | | | % |
| 11 | Navigasi & UI | 9 | | | % |
| 12 | Responsiveness | 8 | | | % |
| 13 | Performance & Security | 10 | | | % |
| 14 | Error Handling | 9 | | | % |
| 15 | Browser Compatibility | 8 | | | % |
| | **TOTAL** | **173** | | | **%** |

---

## CATATAN TESTING

### Bug yang Ditemukan:
```
[Tulis bug yang ditemukan di sini]

Contoh:
1. BUG-001: [Galeri] - Foto tidak muncul setelah upload
   Severity: High
   Status: Open
   
2. BUG-002: [Login] - Error message tidak muncul
   Severity: Medium
   Status: Fixed
```

### Rekomendasi:
```
[Tulis rekomendasi perbaikan di sini]

Contoh:
1. Tambahkan loading indicator saat upload foto
2. Perbaiki validasi form di step 2 pendaftaran
3. Improve error message agar lebih informatif
```

---

## SIGN OFF

**Tester:**
- Nama: _____________________________
- Tanggal: _____________________________
- Tanda Tangan: _____________________________

**Reviewer:**
- Nama: _____________________________
- Tanggal: _____________________________
- Tanda Tangan: _____________________________

**Project Manager:**
- Nama: _____________________________
- Tanggal: _____________________________
- Tanda Tangan: _____________________________

---

**Dokumen ini dibuat pada:** 25 Mei 2026  
**Versi Dokumen:** 1.0  
**Total Test Cases:** 173  
**Status:** ☐ Draft ☐ In Progress ☐ Completed

---

**END OF DOCUMENT**
