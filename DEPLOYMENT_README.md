# 🚀 Deployment Guide - Sistem PPDB

> **Panduan lengkap untuk deploy sistem PPDB ke production**

---

## 📚 Dokumentasi Hosting

Pilih sesuai kebutuhan:

| File | Deskripsi | Untuk Siapa |
|------|-----------|-------------|
| **`HOSTING_SUMMARY.md`** | 📋 Ringkasan semua opsi hosting | **BACA INI DULU** |
| **`QUICK_HOSTING_GUIDE.md`** | ⚡ Panduan tercepat (Railway + Vercel) | Pemula, butuh cepat |
| **`CARA_HOSTING_AREON.md`** | 📖 Panduan lengkap (VPS, Shared, dll) | Advanced, full control |

---

## ⚡ Quick Deploy (30 Menit)

### Metode: Railway (Backend) + Vercel (Frontend)

#### **Prerequisites:**
- [ ] Akun GitHub
- [ ] Akun Railway.app (daftar gratis)
- [ ] Akun Vercel.com (daftar gratis)

#### **Step by Step:**

1. **Push Code ke GitHub:**
   ```bash
   # Di folder project
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/USERNAME/ppdb-sistem.git
   git push -u origin main
   ```

2. **Deploy Backend ke Railway:**
   - Login ke [railway.app](https://railway.app)
   - **New Project** → **Deploy from GitHub**
   - Pilih repo `ppdb-sistem`
   - **Add Database** → **MySQL**
   - Set **Environment Variables** dari Railway dashboard:
     ```
     DB_HOST = (copy dari Railway MySQL)
     DB_USER = (copy dari Railway MySQL)
     DB_PASS = (copy dari Railway MySQL)
     DB_NAME = (copy dari Railway MySQL)
     DB_PORT = 3306
     ```
   - Railway auto-deploy!
   - Copy URL backend: `https://xxx.up.railway.app`

3. **Import Database:**
   - Connect ke Railway MySQL via DBeaver:
     - Host: (dari Railway)
     - User: (dari Railway)
     - Password: (dari Railway)
     - Port: (dari Railway)
   - Import file `db_ppdb_export.sql`
   - Import file `db_admin_export.sql`

4. **Update Frontend .env:**
   ```bash
   cd frontend
   # Edit .env
   VITE_API_URL=https://xxx.up.railway.app/api
   ```
   Commit dan push ke GitHub

5. **Deploy Frontend ke Vercel:**
   - Login ke [vercel.com](https://vercel.com)
   - **Import Project** → Pilih repo GitHub
   - Root Directory: **`frontend`** ⚠️ PENTING!
   - Klik **Deploy**
   - Dapat URL: `https://ppdb-sistem.vercel.app`

6. **Update CORS Backend:**
   ```python
   # Edit main.py
   origins = [
       "https://ppdb-sistem.vercel.app",
       "http://localhost:5173",  # keep untuk development
   ]
   ```
   Commit dan push → Railway auto-redeploy

7. **✅ DONE! Test di browser:**
   - `https://ppdb-sistem.vercel.app`

**Biaya:** $5/bulan (Railway free credit cukup untuk project kecil)

---

## 🇮🇩 Deploy di VPS Indonesia (Full Control)

### Metode: VPS IDCloudHost / Niagahoster

#### **Prerequisites:**
- [ ] Akun VPS (IDCloudHost/Niagahoster/Areon)
- [ ] Domain (optional, bisa pakai IP dulu)
- [ ] FileZilla untuk upload files
- [ ] PuTTY untuk SSH (Windows)

#### **Step by Step:**

**Baca panduan lengkap di:** `CARA_HOSTING_AREON.md`

**Ringkasan:**
1. Sewa VPS (Rp 30k/bulan untuk VPS basic)
2. Connect via SSH
3. Install Python, MySQL, Nginx, Supervisor
4. Upload backend code
5. Setup database
6. Setup Supervisor (keep backend running)
7. Setup Nginx reverse proxy
8. Upload frontend build ke public_html
9. Setup domain DNS

**Biaya:** ~Rp 55k/bulan (VPS + domain)

---

## 📂 Files untuk Production

### **Backend Files:**
```
.env.production         → Template environment variables (ganti values)
main.py                 → Update CORS dengan domain production
requirements.txt        → Dependencies Python
app/                    → Semua code backend
static/                 → Folder untuk uploads
```

### **Frontend Files:**
```
frontend/.env.production  → Template frontend env (ganti API URL)
frontend/.htaccess        → Config untuk React Router (upload ke hosting)
frontend/dist/            → Build result (upload semua isinya)
```

---

## 🔧 Pre-Deployment Checklist

### **Backend:**
- [ ] Update `main.py` CORS dengan domain production
- [ ] Copy `.env.production` → `.env` dan isi credentials hosting
- [ ] Test koneksi database
- [ ] Install semua dependencies dari `requirements.txt`
- [ ] Test run: `uvicorn main:app --host 0.0.0.0 --port 8000`

### **Frontend:**
- [ ] Update `.env` dengan URL backend production
- [ ] Build: `npm run build`
- [ ] Test build local: `npm run preview`
- [ ] Copy file `.htaccess` ke folder `dist/`

### **Database:**
- [ ] Export database lokal (`db_ppdb.sql`, `db_admin.sql`)
- [ ] Buat database di hosting
- [ ] Import SQL files
- [ ] Verifikasi semua tabel ter-import

---

## 🧪 Testing Checklist

Setelah deploy, test semua fitur:

### **Backend API:**
- [ ] Root endpoint: `https://api.domain.com/` → Return JSON message
- [ ] API Docs: `https://api.domain.com/docs` → Swagger UI muncul
- [ ] Login: Test `/api/auth/login` → Return token
- [ ] Database: Test CRUD operations

### **Frontend:**
- [ ] Homepage load: `https://domain.com`
- [ ] Login page: Username/password form muncul
- [ ] Register siswa: Multi-step form working
- [ ] Dashboard admin: Load data dari backend
- [ ] Upload file: Test upload foto/dokumen
- [ ] Routing: Test semua pages (refresh page harusnya tetap work)

### **Integration:**
- [ ] Frontend bisa call backend API
- [ ] No CORS errors
- [ ] Authentication working (login → dashboard)
- [ ] Data muncul di frontend dari database

---

## 🔐 Security Checklist

Before going live:

- [ ] Change all default passwords (database, admin user)
- [ ] Generate new SECRET_KEY untuk production
- [ ] Update CORS origins (only allow production domain)
- [ ] Setup HTTPS/SSL (Let's Encrypt gratis)
- [ ] Hide `.env` file (pastikan tidak bisa diakses public)
- [ ] Setup firewall di VPS (allow port 80, 443, 22 only)
- [ ] Disable database remote access (kecuali dari allowed IPs)
- [ ] Backup database regular (daily/weekly)

---

## 📊 Monitoring & Maintenance

### **Setup Monitoring:**

1. **UptimeRobot** (gratis) - Monitor website 24/7
   - https://uptimerobot.com
   - Add monitor untuk frontend dan backend URL
   - Get email alert kalau website down

2. **Google Analytics** (optional) - Track visitors
   - Add tracking code ke `index.html`

### **Regular Maintenance:**

**Daily:**
- Check website masih online
- Check error logs (kalau ada email alert)

**Weekly:**
- Backup database
- Check disk space (VPS)
- Review error logs

**Monthly:**
- Update dependencies (jika ada security updates)
- Review and optimize database (clear old logs)
- Check hosting billing

---

## 🆘 Common Issues & Solutions

### **Issue: Website down / 502 Bad Gateway**

**VPS:**
```bash
ssh root@IP_VPS
supervisorctl status ppdb-backend
supervisorctl restart ppdb-backend
tail -f /var/log/ppdb-backend.log
```

**Railway:**
- Check Railway dashboard → Logs tab
- Check database connection
- Redeploy if needed

---

### **Issue: CORS Error**

```
Access-Control-Allow-Origin error
```

**Solution:**
```python
# main.py - update origins
origins = [
    "https://your-production-domain.com",
    "https://www.your-production-domain.com",
]
```
Restart backend

---

### **Issue: 404 on React Routes**

```
Page works on home, but 404 when refresh
```

**Solution:**
- Upload `.htaccess` file ke root directory
- Restart Apache (jika VPS)

---

### **Issue: Database Connection Error**

```
Access denied for user 'xxx'@'localhost'
```

**Solution:**
- Check `.env` credentials (DB_HOST, DB_USER, DB_PASS, DB_NAME)
- Check database user privileges di phpMyAdmin
- Test connection: `mysql -u USER -p DATABASE`

---

### **Issue: Static Files Not Loading**

```
Images/CSS/JS not loading
```

**Solution:**
- Check Nginx config (jika VPS): `/static` path
- Check permissions: `chmod -R 755 /path/to/static`
- Clear browser cache

---

## 💰 Cost Estimation

### **Option 1: Cloud (Railway + Vercel)**
| Item | Cost |
|------|------|
| Railway (Backend + DB) | $5/month |
| Vercel (Frontend) | Free |
| Domain .com | $12/year |
| **TOTAL** | **~$6/month** |

### **Option 2: VPS Indonesia**
| Item | Cost |
|------|------|
| VPS IDCloudHost | Rp 30k/month |
| Domain .com | Rp 150k/year |
| **TOTAL** | **~Rp 43k/month** |

### **Option 3: Hybrid**
| Item | Cost |
|------|------|
| Railway (Backend) | $5/month |
| Niagahoster (Frontend) | Rp 25k/month |
| Domain included | - |
| **TOTAL** | **~Rp 105k/month** |

---

## 📞 Support Resources

### **Hosting Support:**
- **Railway:** https://railway.app/help
- **Vercel:** https://vercel.com/support
- **IDCloudHost:** https://idcloudhost.com/support
- **Niagahoster:** 0804-1-808-888

### **Technical Docs:**
- **FastAPI:** https://fastapi.tiangolo.com/deployment/
- **Vite Build:** https://vitejs.dev/guide/build.html
- **Nginx Config:** https://nginx.org/en/docs/

### **Community:**
- FastAPI Discord: https://discord.gg/fastapi
- React Discord: https://discord.gg/react

---

## 🎯 Recommended Reading Order

**Untuk Pemula:**
1. `HOSTING_SUMMARY.md` ← Overview semua opsi
2. `QUICK_HOSTING_GUIDE.md` ← Deploy dengan Railway + Vercel
3. Test di production
4. Baca `CARA_HOSTING_AREON.md` kalau mau explore VPS

**Untuk Advanced:**
1. `HOSTING_SUMMARY.md` ← Overview
2. `CARA_HOSTING_AREON.md` ← Setup VPS lengkap
3. Setup monitoring & backup
4. Optimize performance

---

## ✅ Final Checklist

Sebelum presentasi/submit skripsi:

- [ ] Website online dan bisa diakses publik
- [ ] Semua fitur working (login, register, upload, dll)
- [ ] No console errors
- [ ] HTTPS enabled (SSL)
- [ ] Database sudah ada sample data
- [ ] Admin account sudah dibuat
- [ ] User manual sudah disiapkan
- [ ] URL sudah di-share ke dosen pembimbing
- [ ] Backup database tersimpan

---

**🎉 Selamat! Sistem PPDB kamu sudah live!**

---

_Last updated: 2026-06-17_
