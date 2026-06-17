# 🚀 Panduan Hosting Sistem PPDB di Areon Host / Hosting Indonesia

## 📋 Daftar Isi
1. [Persiapan Sebelum Hosting](#persiapan)
2. [Pilihan Paket Hosting](#paket-hosting)
3. [Setup Database MySQL](#setup-database)
4. [Deploy Backend (FastAPI)](#deploy-backend)
5. [Deploy Frontend (React)](#deploy-frontend)
6. [Konfigurasi Domain](#konfigurasi-domain)
7. [Testing & Troubleshooting](#testing)
8. [Maintenance](#maintenance)

---

## 🎯 Persiapan Sebelum Hosting {#persiapan}

### ✅ Checklist Yang Dibutuhkan:

- [ ] **Akun Hosting** (Areon Host / Niagahoster / IDCloudHost)
- [ ] **Domain** (contoh: ppdb-sekolah.com) - bisa beli terpisah atau bundling
- [ ] **Source Code** sudah siap (backend + frontend)
- [ ] **Database MySQL** sudah siap di-export
- [ ] **FileZilla** atau FTP client untuk upload files
- [ ] **PuTTY/SSH client** untuk akses terminal (optional)

### 📦 Paket Hosting yang Cocok:

| Hosting | Paket | Harga/tahun | Spesifikasi | Cocok? |
|---------|-------|-------------|-------------|--------|
| **Areon Host** | Bisnis | ~Rp 300k | 3GB disk, unlimited bandwidth | ✅ Cocok |
| **Niagahoster** | Pelajar | ~Rp 180k | 3GB disk, Python support | ✅ Cocok |
| **IDCloudHost** | VPS Lite | ~Rp 360k | 1 CPU, 1GB RAM, full control | ✅ Ideal |
| **Rumahweb** | Student | ~Rp 250k | 2GB disk, Python support | ✅ Cocok |

**Rekomendasi:** 
- **Shared Hosting** (Areon/Niagahoster) → Untuk demo/skripsi (lebih murah)
- **VPS** (IDCloudHost) → Untuk production/jangka panjang (lebih kontrol)

---

## 🗄️ Setup Database MySQL {#setup-database}

### Langkah 1: Buat Database di cPanel/Control Panel

1. **Login ke cPanel** hosting kamu
2. Cari menu **"MySQL Databases"** atau **"Database MySQL"**
3. **Buat Database Baru:**
   ```
   Nama Database: ppdbuser_dbppdb
   ```
   (Biasanya ada prefix otomatis dari hosting, misal: ppdbuser_)

4. **Buat User Database:**
   ```
   Username: ppdbuser_admin
   Password: [Generate password yang kuat]
   ```

5. **Tambahkan User ke Database:**
   - Pilih user yang baru dibuat
   - Pilih database yang baru dibuat
   - Centang **"ALL PRIVILEGES"**
   - Klik **"Add"**

6. **Catat Informasi Database:**
   ```
   DB_HOST: localhost (atau IP yang diberikan hosting)
   DB_USER: ppdbuser_admin
   DB_PASS: [password yang dibuat]
   DB_NAME: ppdbuser_dbppdb
   DB_PORT: 3306 (default MySQL)
   ```

### Langkah 2: Import Database dari Lokal

#### **A. Export Database Lokal (di Komputer Kamu):**

1. Buka **DBeaver** atau **MySQL Workbench**
2. Connect ke database lokal (port 3307)
3. **Export Database:**
   - Right-click database `db_ppdb`
   - Pilih **"Tools" → "Dump database"** (DBeaver)
   - Atau **"Data Export"** (MySQL Workbench)
   - Pilih format **SQL**
   - Save sebagai `db_ppdb_export.sql`

4. **Export Database Admin:**
   - Lakukan hal yang sama untuk `db_admin`
   - Save sebagai `db_admin_export.sql`

**Atau via Command Line:**
```bash
# Export db_ppdb
mysqldump -u root -p -P 3307 db_ppdb > db_ppdb_export.sql

# Export db_admin
mysqldump -u root -p -P 3307 db_admin > db_admin_export.sql
```

#### **B. Import ke Hosting:**

**Metode 1: Via phpMyAdmin (Mudah)**
1. Login ke **cPanel** → Buka **phpMyAdmin**
2. Pilih database `ppdbuser_dbppdb`
3. Klik tab **"Import"**
4. Klik **"Choose File"** → pilih `db_ppdb_export.sql`
5. Scroll down, klik **"Go"**
6. Tunggu sampai selesai (ada notifikasi sukses)

**Metode 2: Via SSH (Untuk File Besar)**
```bash
# Connect via SSH
ssh username@your-domain.com

# Upload file dulu via FTP ke folder home

# Import database
mysql -u ppdbuser_admin -p ppdbuser_dbppdb < db_ppdb_export.sql
```

### Langkah 3: Verifikasi Database

1. Buka **phpMyAdmin**
2. Cek tabel sudah ter-import semua:
   - `siswa`
   - `pendaftaran`
   - `alamat`
   - `keluarga`
   - `prestasi`
   - `jadwal`
   - `pengumuman`
   - `admin`
   - dll.

---

## 🐍 Deploy Backend (FastAPI) {#deploy-backend}

### ⚠️ PENTING: Hosting Shared Limitation

**Hosting shared** seperti Areon Host **TIDAK SUPPORT FastAPI secara native** karena:
- FastAPI butuh Python server (Uvicorn) yang harus running 24/7
- Shared hosting biasanya hanya support PHP, HTML, WordPress
- FastAPI butuh port custom (8000) yang tidak tersedia di shared hosting

### 🎯 Solusi: 3 Opsi Deploy Backend

---

#### **OPSI 1: Deploy Backend di VPS (REKOMENDASI)** ⭐

**Paket VPS Indonesia:**
- **IDCloudHost VPS SSD 1** (~Rp 30k/bulan): 1 CPU, 1GB RAM, 25GB SSD
- **Niagahoster Cloud 1** (~Rp 50k/bulan): 1 CPU, 1GB RAM
- **Areon Host VPS** (~Rp 40k/bulan)

**Langkah Deploy di VPS:**

1. **Connect ke VPS via SSH:**
   ```bash
   ssh root@IP_VPS_KAMU
   ```

2. **Install Dependencies:**
   ```bash
   # Update system
   apt update && apt upgrade -y
   
   # Install Python 3.10+
   apt install python3 python3-pip python3-venv -y
   
   # Install MySQL client
   apt install mysql-client -y
   
   # Install Nginx (untuk reverse proxy)
   apt install nginx -y
   
   # Install supervisor (untuk keep FastAPI running)
   apt install supervisor -y
   ```

3. **Upload Backend Code:**
   ```bash
   # Di komputer lokal, upload via SCP
   scp -r c:\Users\Triah\OneDrive\Desktop\ppdb\app root@IP_VPS:/var/www/ppdb-backend/
   scp c:\Users\Triah\OneDrive\Desktop\ppdb\main.py root@IP_VPS:/var/www/ppdb-backend/
   scp c:\Users\Triah\OneDrive\Desktop\ppdb\requirements.txt root@IP_VPS:/var/www/ppdb-backend/
   ```

4. **Setup Python Virtual Environment:**
   ```bash
   # Di VPS
   cd /var/www/ppdb-backend
   
   # Buat virtual environment
   python3 -m venv venv
   
   # Aktifkan virtual environment
   source venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   ```

5. **Buat File .env di VPS:**
   ```bash
   nano /var/www/ppdb-backend/.env
   ```
   
   Isi dengan:
   ```env
   DB_HOST=localhost
   DB_USER=ppdbuser_admin
   DB_PASS=password_database_hosting
   DB_NAME=ppdbuser_dbppdb
   DB_PORT=3306
   DB_ADMIN_NAME=ppdbuser_dbadmin
   
   # Email Configuration (jika perlu)
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USER=email@gmail.com
   SMTP_PASSWORD=app_password
   SMTP_FROM_EMAIL=email@gmail.com
   SMTP_FROM_NAME=PPDB Sekolah
   ```
   
   Save: `CTRL+X` → `Y` → `Enter`

6. **Test Run Backend:**
   ```bash
   # Test run manual
   cd /var/www/ppdb-backend
   source venv/bin/activate
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```
   
   Buka browser: `http://IP_VPS:8000` → Harusnya muncul `{"message": "PPDB API is running"}`

7. **Setup Supervisor (Keep FastAPI Running):**
   ```bash
   nano /etc/supervisor/conf.d/ppdb-backend.conf
   ```
   
   Isi dengan:
   ```ini
   [program:ppdb-backend]
   command=/var/www/ppdb-backend/venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000
   directory=/var/www/ppdb-backend
   user=root
   autostart=true
   autorestart=true
   redirect_stderr=true
   stdout_logfile=/var/log/ppdb-backend.log
   ```
   
   Save dan restart supervisor:
   ```bash
   supervisorctl reread
   supervisorctl update
   supervisorctl start ppdb-backend
   supervisorctl status  # Check status
   ```

8. **Setup Nginx Reverse Proxy:**
   ```bash
   nano /etc/nginx/sites-available/ppdb-backend
   ```
   
   Isi dengan:
   ```nginx
   server {
       listen 80;
       server_name api.ppdb-sekolah.com;  # Ganti dengan domain kamu
       
       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
       }
       
       location /static {
           alias /var/www/ppdb-backend/static;
       }
   }
   ```
   
   Enable site:
   ```bash
   ln -s /etc/nginx/sites-available/ppdb-backend /etc/nginx/sites-enabled/
   nginx -t  # Test config
   systemctl restart nginx
   ```

9. **Update CORS di main.py:**
   ```python
   origins = [
       "http://localhost:5173",
       "https://ppdb-sekolah.com",  # Domain frontend
       "https://www.ppdb-sekolah.com",
       "https://api.ppdb-sekolah.com",  # Domain backend
   ]
   ```

10. **Restart Backend:**
    ```bash
    supervisorctl restart ppdb-backend
    ```

✅ **Backend sekarang jalan di:** `http://api.ppdb-sekolah.com`

---

#### **OPSI 2: Deploy Backend di PythonAnywhere (GRATIS)** 🆓

**Keuntungan:**
- Gratis untuk 1 web app
- Support Python/FastAPI
- Sudah termasuk MySQL database

**Kekurangan:**
- Performa terbatas di free tier
- Domain: `username.pythonanywhere.com` (tidak bisa custom di free)

**Langkah:**

1. **Daftar di [PythonAnywhere.com](https://www.pythonanywhere.com)**
2. **Upgrade ke Paid** jika mau custom domain ($5/bulan)
3. **Upload code via Git atau manual upload**
4. **Setup Web App:**
   - Dashboard → Web → Add new web app
   - Pilih **Manual Configuration** → Python 3.10
   - Setup WSGI file untuk FastAPI
5. **Setup database:** Buat MySQL database di PythonAnywhere
6. **Install requirements:** Di Console, jalankan `pip install -r requirements.txt`
7. **Reload web app**

Dokumentasi: https://help.pythonanywhere.com/pages/FastAPI/

---

#### **OPSI 3: Deploy Backend di Railway/Render (CLOUD)** ☁️

**Railway.app (Rekomendasi):**

1. **Daftar di [Railway.app](https://railway.app)**
2. **Connect GitHub** (push code backend ke GitHub dulu)
3. **New Project** → Deploy from GitHub repo
4. **Add MySQL Database** dari Railway dashboard
5. **Set Environment Variables** (DB_HOST, DB_USER, dll.)
6. **Auto-deploy** setiap kali push ke GitHub

**Keuntungan:**
- $5 free credit/bulan
- Auto-deploy dari GitHub
- MySQL included
- SSL otomatis
- Domain gratis: `ppdb-backend.railway.app`

**Render.com (Alternatif):**
- Free tier (dengan batasan)
- Similar flow dengan Railway

---

## 🎨 Deploy Frontend (React) {#deploy-frontend}

Frontend **BISA di-hosting di shared hosting** (Areon Host) karena setelah di-build jadi **static files** (HTML, CSS, JS).

### Langkah Deploy Frontend:

#### **1. Build Frontend di Lokal:**

```bash
# Di folder frontend
cd c:\Users\Triah\OneDrive\Desktop\ppdb\frontend

# Update .env dengan URL backend production
# Edit file .env:
VITE_API_URL=https://api.ppdb-sekolah.com/api

# Build untuk production
npm run build
```

Akan menghasilkan folder `dist/` berisi semua files yang siap di-upload.

#### **2. Upload ke Hosting via FTP:**

1. **Download FileZilla** (FTP client): https://filezilla-project.org/
2. **Connect ke Hosting:**
   - Host: `ftp.ppdb-sekolah.com` (atau IP hosting)
   - Username: `username_cpanel`
   - Password: `password_cpanel`
   - Port: `21`
3. **Upload Files:**
   - Di sisi kanan (remote), masuk ke folder `public_html/`
   - Di sisi kiri (local), masuk ke `c:\Users\Triah\OneDrive\Desktop\ppdb\frontend\dist\`
   - Drag semua files di folder `dist/` ke `public_html/`
   - Tunggu sampai upload selesai

#### **3. Setup .htaccess untuk React Router:**

Buat file `.htaccess` di `public_html/`:

```apache
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteBase /
  RewriteRule ^index\.html$ - [L]
  RewriteCond %{REQUEST_FILENAME} !-f
  RewriteCond %{REQUEST_FILENAME} !-d
  RewriteCond %{REQUEST_FILENAME} !-l
  RewriteRule . /index.html [L]
</IfModule>
```

Upload file ini ke `public_html/.htaccess`

#### **4. Verifikasi:**

Buka browser: `https://ppdb-sekolah.com` → Frontend harusnya muncul!

---

## 🌐 Konfigurasi Domain {#konfigurasi-domain}

### Jika Backend di VPS Terpisah:

1. **Login ke Domain Management** (di tempat beli domain)
2. **Tambah DNS Record:**
   
   | Type | Name | Value | TTL |
   |------|------|-------|-----|
   | A | @ | IP_HOSTING_FRONTEND | 14400 |
   | A | www | IP_HOSTING_FRONTEND | 14400 |
   | A | api | IP_VPS_BACKEND | 14400 |

3. **Tunggu DNS Propagation** (15 menit - 24 jam)

### Jika Semua di Satu VPS:

1. **Arahkan domain ke IP VPS:**
   
   | Type | Name | Value | TTL |
   |------|------|-------|-----|
   | A | @ | IP_VPS | 14400 |
   | A | www | IP_VPS | 14400 |

2. **Setup Nginx untuk Frontend:**
   ```nginx
   server {
       listen 80;
       server_name ppdb-sekolah.com www.ppdb-sekolah.com;
       
       root /var/www/ppdb-frontend/dist;
       index index.html;
       
       location / {
           try_files $uri $uri/ /index.html;
       }
   }
   ```

---

## 🧪 Testing & Troubleshooting {#testing}

### ✅ Checklist Testing:

- [ ] **Backend:** Buka `https://api.ppdb-sekolah.com` → Muncul `{"message": "PPDB API is running"}`
- [ ] **Backend Docs:** Buka `https://api.ppdb-sekolah.com/docs` → Swagger UI muncul
- [ ] **Frontend:** Buka `https://ppdb-sekolah.com` → Homepage muncul
- [ ] **API Connection:** Login di frontend → Harusnya berhasil
- [ ] **Database:** Coba daftar siswa baru → Data masuk ke database
- [ ] **Upload File:** Upload foto → File tersimpan

### 🔧 Common Issues:

#### **Issue 1: CORS Error**
```
Access to XMLHttpRequest has been blocked by CORS policy
```

**Solusi:** Update `main.py` origins:
```python
origins = [
    "https://ppdb-sekolah.com",
    "https://www.ppdb-sekolah.com",
]
```

#### **Issue 2: 404 Not Found di Frontend Routes**
```
Refresh page → 404 Not Found
```

**Solusi:** Pastikan `.htaccess` sudah di-upload dengan benar

#### **Issue 3: Backend Tidak Jalan**
```
502 Bad Gateway atau Connection Refused
```

**Solusi:** 
```bash
# Check supervisor status
supervisorctl status ppdb-backend

# Check logs
tail -f /var/log/ppdb-backend.log

# Restart
supervisorctl restart ppdb-backend
```

#### **Issue 4: Database Connection Error**
```
Access denied for user 'ppdbuser_admin'@'localhost'
```

**Solusi:** 
- Cek username/password database di `.env`
- Cek user database privileges di phpMyAdmin
- Cek `DB_HOST` (biasanya `localhost`)

#### **Issue 5: Static Files Tidak Muncul**
```
Gambar/CSS tidak load
```

**Solusi:** 
- Cek path di Nginx config
- Pastikan folder `static/` ter-upload
- Check permissions: `chmod -R 755 /var/www/ppdb-backend/static`

---

## 🔄 Maintenance {#maintenance}

### Update Code:

**Frontend:**
```bash
# Di lokal
npm run build

# Upload dist/ via FTP ke public_html/
```

**Backend (VPS):**
```bash
# Upload via SCP
scp -r app/ root@IP_VPS:/var/www/ppdb-backend/

# Restart backend
ssh root@IP_VPS
supervisorctl restart ppdb-backend
```

### Backup Database:

**Via cPanel:**
1. cPanel → Backup → Download a MySQL Database Backup

**Via SSH:**
```bash
mysqldump -u ppdbuser_admin -p ppdbuser_dbppdb > backup_$(date +%Y%m%d).sql
```

### Monitor Logs:

```bash
# Backend logs
tail -f /var/log/ppdb-backend.log

# Nginx logs
tail -f /var/log/nginx/error.log
```

---

## 💰 Estimasi Biaya

| Item | Harga/Tahun | Keterangan |
|------|-------------|------------|
| **Domain .com** | Rp 150k | ppdb-sekolah.com |
| **Hosting Shared** (frontend) | Rp 300k | Areon Host Bisnis |
| **VPS** (backend) | Rp 360k | IDCloudHost VPS SSD 1 |
| **SSL Certificate** | GRATIS | Let's Encrypt |
| **TOTAL** | **~Rp 810k/tahun** | **~Rp 68k/bulan** |

### Alternatif Lebih Murah:

| Item | Harga/Tahun |
|------|-------------|
| Domain .my.id | Rp 15k |
| Railway.app (backend) | $5 = Rp 750k |
| Vercel/Netlify (frontend) | GRATIS |
| **TOTAL** | **~Rp 765k/tahun** |

---

## 🎯 Rekomendasi Final

### Untuk Demo/Skripsi (Jangka Pendek):
✅ **Frontend:** Vercel/Netlify (gratis)  
✅ **Backend:** Railway.app ($5/bulan)  
✅ **Database:** Railway MySQL (included)  
💰 **Biaya:** ~$5/bulan = Rp 75k/bulan

### Untuk Production (Jangka Panjang):
✅ **Frontend:** Areon Host Shared (Rp 300k/tahun)  
✅ **Backend:** IDCloudHost VPS (Rp 360k/tahun)  
✅ **Database:** MySQL di VPS  
💰 **Biaya:** ~Rp 660k/tahun = Rp 55k/bulan

---

## 📞 Support

Jika ada masalah, hubungi:
- **Areon Host Support:** support@areonhost.com
- **IDCloudHost Support:** https://idcloudhost.com/support
- **Niagahoster Support:** 0804-1-808-888

---

**Good luck dengan hosting! 🚀**
