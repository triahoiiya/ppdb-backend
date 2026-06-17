# 📦 Cara Memisahkan Backend dan Frontend

> Panduan lengkap untuk memisahkan project menjadi 2 folder terpisah

---

## 🎯 Kenapa Perlu Dipisahkan?

### **Keuntungan Pisahkan:**
✅ **Deployment lebih fleksibel** - Backend & frontend bisa di-host di tempat berbeda  
✅ **Version control lebih mudah** - Git commit lebih organized  
✅ **Scaling lebih mudah** - Backend & frontend bisa di-scale terpisah  
✅ **Team collaboration** - Backend dev & frontend dev bisa kerja parallel  
✅ **Hosting lebih murah** - Frontend di shared hosting, backend di VPS/cloud  

### **Best Practice Industry:**
- Backend → Repo terpisah (atau folder terpisah)
- Frontend → Repo terpisah (atau folder terpisah)
- Komunikasi via REST API

---

## ⚡ Cara Cepat (Otomatis)

### **Opsi 1: Pakai Script Otomatis** ⭐ TERMUDAH

1. **Jalankan script:**
   ```
   Double-click file: PISAHKAN_PROJECT.bat
   ```

2. **Script akan membuat 2 folder baru di Desktop:**
   ```
   Desktop/
   ├── ppdb-backend/    ← Backend files
   ├── ppdb-frontend/   ← Frontend files
   └── ppdb/            ← Folder lama (backup)
   ```

3. **Selesai!** Folder lama TIDAK dihapus (untuk backup)

4. **Test masing-masing:**
   ```bash
   # Test Backend
   cd Desktop\ppdb-backend
   START-BACKEND.bat
   
   # Test Frontend (terminal baru)
   cd Desktop\ppdb-frontend
   START-FRONTEND.bat
   ```

5. **Kalau sudah OK, hapus folder lama:**
   ```
   Delete folder: Desktop\ppdb
   ```

---

## 🔧 Cara Manual (Step by Step)

### **Step 1: Buat Folder Baru**

```bash
# Di Desktop
cd %USERPROFILE%\OneDrive\Desktop

# Buat folder backend
mkdir ppdb-backend

# Buat folder frontend
mkdir ppdb-frontend
```

---

### **Step 2: Pindahkan Backend Files**

**Copy files ini ke `ppdb-backend/`:**

```
ppdb-backend/
├── app/              ← Copy dari ppdb/app/
├── main.py           ← Copy dari ppdb/main.py
├── requirements.txt  ← Copy dari ppdb/requirements.txt
├── .env              ← Copy dari ppdb/.env
├── .env.production   ← Copy dari ppdb/.env.production
├── START-BACKEND.bat ← Copy dari ppdb/1-START-BACKEND.bat (rename)
├── README.md         ← Copy dari ppdb/README_BACKEND.md (rename)
└── (dokumentasi lain)
```

**Via Command Line:**
```bash
cd %USERPROFILE%\OneDrive\Desktop\ppdb

# Copy app folder
xcopy app ..\ppdb-backend\app\ /E /I /Y

# Copy files
copy main.py ..\ppdb-backend\
copy requirements.txt ..\ppdb-backend\
copy .env ..\ppdb-backend\
copy .env.production ..\ppdb-backend\
copy 1-START-BACKEND.bat ..\ppdb-backend\START-BACKEND.bat

# Copy dokumentasi
copy *.md ..\ppdb-backend\
```

---

### **Step 3: Pindahkan Frontend Files**

**Copy semua isi folder `frontend/` ke `ppdb-frontend/`:**

```
ppdb-frontend/
├── src/              ← Copy dari ppdb/frontend/src/
├── public/           ← Copy dari ppdb/frontend/public/
├── node_modules/     ← Copy dari ppdb/frontend/node_modules/
├── package.json      ← Copy dari ppdb/frontend/package.json
├── package-lock.json ← Copy dari ppdb/frontend/package-lock.json
├── vite.config.js    ← Copy dari ppdb/frontend/vite.config.js
├── tailwind.config.js ← Copy dari ppdb/frontend/tailwind.config.js
├── .env              ← Copy dari ppdb/frontend/.env
├── .env.production   ← Copy dari ppdb/frontend/.env.production
├── .htaccess         ← Copy dari ppdb/frontend/.htaccess
├── START-FRONTEND.bat ← Copy dari ppdb/2-START-FRONTEND.bat (rename)
└── README.md         ← Copy dari ppdb/README_FRONTEND.md (rename)
```

**Via Command Line:**
```bash
cd %USERPROFILE%\OneDrive\Desktop\ppdb

# Copy semua isi folder frontend
xcopy frontend ..\ppdb-frontend\ /E /I /Y

# Copy startup script
copy 2-START-FRONTEND.bat ..\ppdb-frontend\START-FRONTEND.bat

# Copy README
copy README_FRONTEND.md ..\ppdb-frontend\README.md
```

---

### **Step 4: Update Path di Startup Scripts**

#### **Backend: `START-BACKEND.bat`**

Edit file di `ppdb-backend/START-BACKEND.bat`:

**SEBELUM:**
```batch
cd /d "c:\Users\Triah\OneDrive\Desktop\ppdb"
```

**SESUDAH:**
```batch
cd /d "c:\Users\Triah\OneDrive\Desktop\ppdb-backend"
```

#### **Frontend: `START-FRONTEND.bat`**

Edit file di `ppdb-frontend/START-FRONTEND.bat`:

**SEBELUM:**
```batch
cd /d "c:\Users\Triah\OneDrive\Desktop\ppdb\frontend"
```

**SESUDAH:**
```batch
cd /d "c:\Users\Triah\OneDrive\Desktop\ppdb-frontend"
```

---

### **Step 5: Verifikasi Files**

#### **Checklist Backend:**
```
ppdb-backend/
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── modules/
│   └── utils/
├── main.py              ✓
├── requirements.txt     ✓
├── .env                 ✓
├── START-BACKEND.bat    ✓
└── README.md            ✓
```

#### **Checklist Frontend:**
```
ppdb-frontend/
├── src/                 ✓
├── public/              ✓
├── node_modules/        ✓
├── package.json         ✓
├── vite.config.js       ✓
├── tailwind.config.js   ✓
├── .env                 ✓
├── .htaccess            ✓
├── START-FRONTEND.bat   ✓
└── README.md            ✓
```

---

## ✅ Testing Setelah Pisah

### **1. Test Backend:**

```bash
cd Desktop\ppdb-backend

# Jalankan backend
START-BACKEND.bat

# Atau manual
uvicorn main:app --reload
```

**Test di browser:**
- http://localhost:8000 → Harusnya muncul JSON message
- http://localhost:8000/docs → Swagger UI

---

### **2. Test Frontend:**

```bash
cd Desktop\ppdb-frontend

# Install dependencies (jika node_modules tidak di-copy)
npm install

# Jalankan frontend
START-FRONTEND.bat

# Atau manual
npm run dev
```

**Test di browser:**
- http://localhost:5173 → Homepage muncul
- Login page → Form muncul
- Coba login → Harusnya bisa connect ke backend

---

### **3. Test Integration:**

1. **Backend running** di port 8000 ✓
2. **Frontend running** di port 5173 ✓
3. **Buka frontend** di browser
4. **Coba login:**
   - Username: admin
   - Password: admin123
5. **Harusnya berhasil** dan redirect ke dashboard

---

## 🔄 Workflow Setelah Dipisah

### **Development:**

**Terminal 1 - Backend:**
```bash
cd Desktop\ppdb-backend
START-BACKEND.bat
# Backend running di http://localhost:8000
```

**Terminal 2 - Frontend:**
```bash
cd Desktop\ppdb-frontend
START-FRONTEND.bat
# Frontend running di http://localhost:5173
```

**Edit Code:**
- Backend: Edit files di `ppdb-backend/`
- Frontend: Edit files di `ppdb-frontend/`
- Both: Auto-reload on save

---

### **Deployment:**

**Backend → Railway/VPS:**
```bash
cd Desktop\ppdb-backend

# Push ke GitHub (backend repo)
git init
git add .
git commit -m "Backend initial"
git remote add origin https://github.com/USER/ppdb-backend.git
git push -u origin main

# Deploy di Railway
# Baca: QUICK_HOSTING_GUIDE.md
```

**Frontend → Vercel/Hosting:**
```bash
cd Desktop\ppdb-frontend

# Build
npm run build

# Vercel: Push ke GitHub
git init
git add .
git commit -m "Frontend initial"
git remote add origin https://github.com/USER/ppdb-frontend.git
git push -u origin main

# Deploy otomatis di Vercel
```

---

## 📁 Git Repository (Opsional tapi Recommended)

### **Opsi 1: 2 Repo Terpisah** ⭐ BEST PRACTICE

**Backend Repo:**
```bash
cd Desktop\ppdb-backend
git init
echo "node_modules/" >> .gitignore
echo "__pycache__/" >> .gitignore
echo "*.pyc" >> .gitignore
echo ".env" >> .gitignore
git add .
git commit -m "Initial backend commit"
git remote add origin https://github.com/USERNAME/ppdb-backend.git
git push -u origin main
```

**Frontend Repo:**
```bash
cd Desktop\ppdb-frontend
git init
echo "node_modules/" >> .gitignore
echo "dist/" >> .gitignore
echo ".env" >> .gitignore
git add .
git commit -m "Initial frontend commit"
git remote add origin https://github.com/USERNAME/ppdb-frontend.git
git push -u origin main
```

---

### **Opsi 2: 1 Repo dengan 2 Folder (Monorepo)**

```bash
cd Desktop
mkdir ppdb-sistem

cd ppdb-sistem
git init

# Copy backend
xcopy ..\ppdb-backend backend\ /E /I /Y

# Copy frontend
xcopy ..\ppdb-frontend frontend\ /E /I /Y

# .gitignore
echo "backend/__pycache__/" >> .gitignore
echo "backend/.env" >> .gitignore
echo "frontend/node_modules/" >> .gitignore
echo "frontend/dist/" >> .gitignore
echo "frontend/.env" >> .gitignore

git add .
git commit -m "Initial commit - monorepo"
git remote add origin https://github.com/USERNAME/ppdb-sistem.git
git push -u origin main
```

**Struktur Monorepo:**
```
ppdb-sistem/
├── backend/
│   ├── app/
│   ├── main.py
│   └── ...
├── frontend/
│   ├── src/
│   ├── package.json
│   └── ...
└── README.md
```

---

## 🔧 Update Environment Variables

### **Backend `.env`:**
```env
# Tetap sama, tidak perlu diubah
DB_HOST=localhost
DB_USER=root
DB_PASS=Admin123!
DB_NAME=db_ppdb
DB_PORT=3307
```

### **Frontend `.env`:**
```env
# Tetap sama untuk development
VITE_API_URL=http://localhost:8000/api

# Untuk production, ganti sesuai backend URL
# VITE_API_URL=https://ppdb-backend.railway.app/api
```

### **CORS di `main.py`:**
```python
# Tetap sama untuk development
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

# Untuk production, tambahkan frontend URL
# origins = [
#     "https://ppdb-sekolah.vercel.app",
# ]
```

---

## 🆘 Troubleshooting

### **Issue: Backend tidak bisa diakses frontend**

```
Network Error / CORS Error
```

**Cek:**
1. Backend running? → http://localhost:8000
2. Frontend `.env` → `VITE_API_URL` benar?
3. Backend CORS → Allow `http://localhost:5173`?

---

### **Issue: Module not found (Backend)**

```
ModuleNotFoundError: No module named 'app'
```

**Solution:**
```bash
cd ppdb-backend
# Pastikan struktur folder app/ ada
# Reinstall dependencies
pip install -r requirements.txt
```

---

### **Issue: Cannot find module (Frontend)**

```
Error: Cannot find module 'react'
```

**Solution:**
```bash
cd ppdb-frontend
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

---

### **Issue: Startup script tidak jalan**

**Solution:** Update path di script:

**Backend:**
```batch
cd /d "%~dp0"
uvicorn main:app --reload
```

**Frontend:**
```batch
cd /d "%~dp0"
npm run dev
```

---

## 📝 Checklist Selesai

- [ ] Folder `ppdb-backend` sudah dibuat
- [ ] Folder `ppdb-frontend` sudah dibuat
- [ ] Backend files ter-copy semua
- [ ] Frontend files ter-copy semua
- [ ] Startup scripts sudah di-update
- [ ] Backend bisa dijalankan (`START-BACKEND.bat`)
- [ ] Frontend bisa dijalankan (`START-FRONTEND.bat`)
- [ ] Frontend bisa connect ke backend (test login)
- [ ] README.md ada di masing-masing folder
- [ ] Folder lama (`ppdb/`) sudah dihapus (atau disimpan backup)

---

## 🎯 Next Steps

Setelah dipisah:

1. **Test semua fitur** untuk memastikan tidak ada yang break
2. **Push ke GitHub** (2 repo terpisah atau monorepo)
3. **Deploy:**
   - Backend → Railway/VPS
   - Frontend → Vercel/Hosting
4. **Update dokumentasi** dengan struktur baru
5. **Share repo** ke dosen pembimbing (jika perlu)

---

## 💡 Tips

- 🔄 **Backup dulu** folder lama sebelum hapus
- 📝 **Test dulu** sebelum delete folder lama
- 🌐 **Push ke GitHub** untuk version control
- 📚 **Baca README.md** di masing-masing folder untuk panduan lebih detail

---

**Happy Coding! 🚀**
