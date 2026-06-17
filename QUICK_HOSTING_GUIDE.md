# ⚡ Quick Hosting Guide - Sistem PPDB

## 🎯 Pilihan Hosting (Simpel)

### **OPSI 1: Full Cloud (TERMUDAH)** ⭐ REKOMENDASI

**Backend + Database:** Railway.app  
**Frontend:** Vercel

**Biaya:** $5/bulan (~Rp 75k/bulan)  
**Setup Time:** 30 menit  
**Kelebihan:** Auto-deploy, SSL gratis, tidak perlu VPS

---

### **OPSI 2: Hosting Indonesia (TERMURAH)**

**Backend:** VPS IDCloudHost (Rp 30k/bulan)  
**Frontend:** Shared Hosting Areon/Niagahoster (Rp 25k/bulan)  
**Database:** MySQL di VPS

**Biaya:** Rp 55k/bulan  
**Setup Time:** 2-3 jam  
**Kelebihan:** Server Indonesia, lebih murah

---

## 🚀 Step-by-Step Tercepat (Railway + Vercel)

### A. Setup Backend di Railway (10 menit)

1. **Daftar di [Railway.app](https://railway.app)** (pakai GitHub)

2. **New Project** → **Deploy from GitHub repo**
   - Kalau belum punya GitHub: upload code ke GitHub dulu

3. **Add Database:**
   - Dashboard → **Add** → **Database** → **MySQL**
   - Railway auto-generate DB credentials

4. **Set Environment Variables:**
   - Klik service backend → **Variables** tab
   - Add variables:
     ```
     DB_HOST=<dari Railway MySQL>
     DB_USER=<dari Railway MySQL>
     DB_PASS=<dari Railway MySQL>
     DB_NAME=<dari Railway MySQL>
     DB_PORT=3306
     ```

5. **Import Database:**
   - Connect ke Railway MySQL via DBeaver
   - Import file `db_ppdb_export.sql`

6. **Deploy:**
   - Railway auto-deploy
   - Dapat URL: `https://ppdb-backend-production.up.railway.app`

---

### B. Setup Frontend di Vercel (5 menit)

1. **Daftar di [Vercel.com](https://vercel.com)** (pakai GitHub)

2. **Update `.env` di frontend:**
   ```env
   VITE_API_URL=https://ppdb-backend-production.up.railway.app/api
   ```
   Commit ke GitHub

3. **Import Project:**
   - Dashboard Vercel → **Add New** → **Project**
   - Pilih repo frontend dari GitHub
   - Klik **Deploy**

4. **Done!**
   - Dapat URL: `https://ppdb-sekolah.vercel.app`

---

### C. Update CORS di Backend (2 menit)

1. **Edit `main.py`:**
   ```python
   origins = [
       "https://ppdb-sekolah.vercel.app",
       "http://localhost:5173",  # untuk development
   ]
   ```

2. **Commit & Push ke GitHub**
   - Railway auto-deploy ulang

---

## ✅ Testing

1. Buka: `https://ppdb-sekolah.vercel.app`
2. Coba login/register
3. Cek API: `https://ppdb-backend-production.up.railway.app/docs`

---

## 🔄 Update Code (Future)

**Frontend:**
```bash
# Update code → commit → push ke GitHub
git add .
git commit -m "update frontend"
git push
# Vercel auto-deploy!
```

**Backend:**
```bash
# Update code → commit → push ke GitHub
git add .
git commit -m "update backend"
git push
# Railway auto-deploy!
```

---

## 💰 Biaya Bulanan

| Service | Biaya |
|---------|-------|
| Railway (Backend + DB) | $5/bulan |
| Vercel (Frontend) | GRATIS |
| Domain (optional) | Rp 12k/bulan |
| **TOTAL** | **~Rp 75k/bulan** |

---

## 📝 Notes

- Railway free tier: $5 credit/bulan (cukup untuk project kecil)
- Vercel free tier: unlimited untuk personal project
- Kalau mau domain custom (.com): Rp 150k/tahun (~Rp 12k/bulan)

---

## 🆘 Butuh Panduan Detail?

Baca: `CARA_HOSTING_AREON.md` untuk panduan lengkap hosting di:
- ✅ VPS (IDCloudHost, DigitalOcean)
- ✅ Shared Hosting (Areon, Niagahoster)
- ✅ PythonAnywhere (free tier)
- ✅ Railway + Render alternatives

---

**Happy Hosting! 🎉**
