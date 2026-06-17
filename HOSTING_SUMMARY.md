# 📦 File-File Hosting yang Sudah Dibuat

## ✅ Files Created:

1. **`CARA_HOSTING_AREON.md`** - Panduan lengkap hosting di Areon Host / VPS Indonesia
2. **`QUICK_HOSTING_GUIDE.md`** - Panduan cepat hosting di Railway + Vercel (TERMUDAH)
3. **`.env.production`** - Template environment variables untuk backend production
4. **`frontend/.env.production`** - Template environment variables untuk frontend production
5. **`frontend/.htaccess`** - File konfigurasi untuk React Router di shared hosting

---

## 🎯 Pilih Metode Hosting

### **Metode 1: Cloud Hosting (TERCEPAT & TERMUDAH)** ⭐

**Platform:** Railway.app (backend) + Vercel (frontend)  
**Biaya:** $5/bulan (~Rp 75k)  
**Setup Time:** 30 menit  
**Panduan:** Baca `QUICK_HOSTING_GUIDE.md`

**Kelebihan:**
- ✅ Setup sangat mudah (click-click aja)
- ✅ Auto-deploy dari GitHub
- ✅ SSL otomatis (HTTPS)
- ✅ Tidak perlu setting server
- ✅ Database MySQL sudah included
- ✅ Cocok untuk demo skripsi

**Cocok untuk:** Demo skripsi, testing, MVP

---

### **Metode 2: VPS Indonesia** 🇮🇩

**Platform:** IDCloudHost VPS + Areon/Niagahoster (frontend)  
**Biaya:** Rp 55k/bulan  
**Setup Time:** 2-3 jam  
**Panduan:** Baca `CARA_HOSTING_AREON.md` (bagian Deploy Backend di VPS)

**Kelebihan:**
- ✅ Server di Indonesia (ping lebih cepat)
- ✅ Lebih murah dalam rupiah
- ✅ Full control server
- ✅ Bisa install apa saja

**Kekurangan:**
- ⚠️ Butuh pengetahuan Linux/SSH
- ⚠️ Setup lebih lama
- ⚠️ Maintenance manual

**Cocok untuk:** Production jangka panjang, full control

---

### **Metode 3: Shared Hosting (TERMURAH tapi TERBATAS)**

**Platform:** Areon Host / Niagahoster Shared Hosting  
**Biaya:** Rp 25k/bulan (frontend only)  
**Setup Time:** 1 jam (frontend only)  
**Panduan:** Baca `CARA_HOSTING_AREON.md` (bagian Deploy Frontend)

**PENTING:** 
- ❌ Shared hosting TIDAK bisa untuk FastAPI backend
- ✅ Hanya untuk frontend (static files)
- ✅ Backend harus di tempat lain (Railway/VPS)

**Cocok untuk:** Frontend only + backend di Railway/VPS

---

## 📋 Checklist Sebelum Hosting

### **Persiapan Files:**

- [ ] Export database lokal (`db_ppdb.sql` dan `db_admin.sql`)
- [ ] Copy `.env.production` → `.env` dan isi dengan data hosting
- [ ] Copy `frontend/.env.production` → `frontend/.env` dan isi URL backend
- [ ] Build frontend: `npm run build` (akan buat folder `dist/`)
- [ ] Siapkan akun GitHub (jika pakai Railway/Vercel)

### **Persiapan Akun:**

- [ ] Buat akun hosting (Railway/Vercel atau Areon/VPS)
- [ ] Beli domain (optional, bisa pakai domain gratis dari hosting)
- [ ] Siapkan email untuk SMTP (jika pakai fitur email)

---

## 🚀 Quick Start (Rekomendasi untuk Pemula)

### **Step 1: Baca Quick Guide**
```
Buka file: QUICK_HOSTING_GUIDE.md
Ikuti panduan Railway + Vercel (paling mudah!)
```

### **Step 2: Prep Files**
```bash
# 1. Update frontend .env
cd frontend
copy .env.production .env
# Edit .env, ganti URL backend

# 2. Build frontend
npm run build
# Akan buat folder dist/
```

### **Step 3: Deploy Backend ke Railway**
```
1. Push code ke GitHub
2. Railway.app → New Project → Deploy from GitHub
3. Add MySQL database
4. Set environment variables
5. Deploy otomatis!
```

### **Step 4: Deploy Frontend ke Vercel**
```
1. Vercel.com → Import Project dari GitHub
2. Deploy otomatis!
3. Dapat URL: https://ppdb-sekolah.vercel.app
```

### **Step 5: Update CORS**
```python
# Edit main.py
origins = [
    "https://ppdb-sekolah.vercel.app",
]
# Push ke GitHub → Railway auto-deploy
```

**DONE!** ✅

---

## 📁 File Structure untuk Upload

### **Frontend (Upload ke Shared Hosting):**
```
public_html/
├── index.html           (dari dist/)
├── assets/              (dari dist/assets/)
│   ├── index-xxx.js
│   ├── index-xxx.css
│   └── ...
├── .htaccess            (dari frontend/.htaccess)
└── robots.txt           (optional)
```

### **Backend (Upload ke VPS):**
```
/var/www/ppdb-backend/
├── app/                 (folder app/)
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── modules/
│   └── utils/
├── main.py
├── requirements.txt
├── .env                 (dari .env.production)
└── static/              (untuk uploads)
    └── uploads/
```

---

## 🔧 Troubleshooting Cepat

### **Error: CORS Policy**
```
Solusi: Update origins di main.py dengan URL frontend production
```

### **Error: 404 Not Found (React Routes)**
```
Solusi: Upload file .htaccess ke public_html/
```

### **Error: Database Connection**
```
Solusi: Cek credentials di .env (DB_HOST, DB_USER, DB_PASS, DB_NAME)
```

### **Error: Backend Not Running (VPS)**
```bash
# Check status
supervisorctl status ppdb-backend

# Restart
supervisorctl restart ppdb-backend

# Check logs
tail -f /var/log/ppdb-backend.log
```

---

## 💡 Tips

1. **Untuk Skripsi/Demo:** Pakai Railway + Vercel (tercepat, tidak ribet)
2. **Untuk Production:** Pakai VPS (lebih kontrol, lebih murah jangka panjang)
3. **Untuk Budget Minim:** Frontend di Niagahoster (Rp 25k/bulan) + Backend di Railway ($5/bulan)
4. **Backup Database:** Export database regular via phpMyAdmin/DBeaver
5. **Monitor Uptime:** Pakai UptimeRobot.com (free) untuk monitor website 24/7

---

## 📞 Bantuan

Kalau ada yang bingung:
1. Baca `QUICK_HOSTING_GUIDE.md` dulu (paling simple)
2. Kalau mau detail lengkap: Baca `CARA_HOSTING_AREON.md`
3. Google error message yang muncul
4. Hubungi support hosting (biasanya fast response)

---

## 🎯 Next Steps

Setelah hosting berhasil:
- [ ] Setup SSL/HTTPS (biasanya otomatis di Railway/Vercel)
- [ ] Setup monitoring (UptimeRobot)
- [ ] Backup database regular
- [ ] Update dokumentasi dengan URL production
- [ ] Test semua fitur di production
- [ ] Siapkan user manual untuk admin sekolah

---

**Good Luck! 🚀**

Sistem PPDB kamu siap go live!
