# 🐍 PPDB Backend - FastAPI

> Backend API untuk Sistem PPDB Online

---

## 📁 Struktur Project

```
ppdb-backend/
├── app/
│   ├── api/          # API routers
│   ├── core/         # Config & security
│   ├── db/           # Database models
│   ├── modules/      # Business logic
│   │   ├── auth/
│   │   ├── siswa/
│   │   ├── jadwal/
│   │   └── ...
│   └── utils/        # Helper functions
├── main.py           # Entry point
├── requirements.txt  # Dependencies
├── .env              # Environment variables
└── README.md         # This file
```

---

## 🚀 Quick Start (Development)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database
- Buat database MySQL (port 3307)
- Update `.env` dengan credentials database
- Database akan auto-create tables saat pertama run

### 3. Run Server
```bash
# Windows
START-BACKEND.bat

# atau manual
uvicorn main:app --reload --port 8000
```

### 4. Test API
- **Root:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs
- **Redoc:** http://localhost:8000/redoc

---

## 🔧 Environment Variables

File: `.env`

```env
# Database
DB_HOST=localhost
DB_USER=root
DB_PASS=Admin123!
DB_NAME=db_ppdb
DB_PORT=3307
DB_ADMIN_NAME=db_admin

# Email (Optional)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

---

## 📚 API Endpoints

### **Authentication**
- `POST /api/auth/login` - Login admin
- `POST /api/auth/register` - Register admin

### **Siswa (Students)**
- `POST /api/siswa/register` - Pendaftaran siswa baru
- `GET /api/siswa` - List semua siswa (admin)
- `GET /api/siswa/{id}` - Detail siswa
- `PATCH /api/siswa/{id}` - Update siswa
- `DELETE /api/siswa/{id}` - Hapus siswa
- `POST /api/siswa/{id}/verify` - Verifikasi siswa
- `POST /api/siswa/{id}/reject` - Tolak siswa

### **Jadwal (Schedule)**
- `GET /api/jadwal` - List jadwal PPDB
- `POST /api/jadwal` - Buat jadwal baru
- `GET /api/jadwal/active` - Jadwal aktif

### **Pengumuman (Announcements)**
- `GET /api/pengumuman` - List pengumuman
- `POST /api/pengumuman` - Buat pengumuman

### **Konten (Content)**
- `GET /api/konten` - List konten website
- `POST /api/konten` - Upload konten

### **Rekap (Reports)**
- `GET /api/rekap/statistik` - Statistik pendaftaran
- `GET /api/rekap/export` - Export data

**Full docs:** http://localhost:8000/docs

---

## 🗄️ Database

### **Databases:**
- `db_ppdb` - Main database (siswa, pendaftaran, alamat, dll)
- `db_admin` - Admin & content (jadwal, pengumuman, konten)

### **Main Tables:**
- `siswa` - Data siswa
- `pendaftaran` - Data pendaftaran
- `alamat` - Alamat siswa
- `keluarga` - Data orang tua/wali
- `prestasi` - Prestasi siswa
- `jadwal` - Jadwal PPDB
- `pengumuman` - Pengumuman
- `admin` - Admin users

### **Connect via DBeaver:**
```
Host: localhost
Port: 3307
User: root
Password: Admin123!
Database: db_ppdb
```

---

## 🔐 Security Features

- ✅ **JWT Authentication** - Token-based auth
- ✅ **Password Hashing** - Bcrypt
- ✅ **Input Validation** - Pydantic validators
- ✅ **SQL Injection Prevention** - SQLAlchemy ORM
- ✅ **CORS Configuration** - Restrict origins

---

## 📦 Dependencies

Main libraries:
- **FastAPI** - Web framework
- **Uvicorn** - ASGI server
- **SQLAlchemy** - ORM
- **Pydantic** - Data validation
- **PyJWT** - JWT authentication
- **Bcrypt** - Password hashing
- **MySQL Connector** - MySQL driver

Install semua: `pip install -r requirements.txt`

---

## 🚀 Deployment

### **Option 1: Railway.app (Cloud)** ⭐ Rekomendasi
```bash
# Push ke GitHub
git init
git add .
git commit -m "Initial commit"
git push

# Deploy di Railway
1. Login railway.app
2. New Project → Deploy from GitHub
3. Add MySQL database
4. Set environment variables
5. Deploy otomatis!
```

### **Option 2: VPS Indonesia**
```bash
# SSH ke VPS
ssh root@IP_VPS

# Install dependencies
apt update
apt install python3 python3-pip python3-venv nginx supervisor -y

# Upload code
scp -r ppdb-backend/ root@IP_VPS:/var/www/

# Setup virtual env
cd /var/www/ppdb-backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Setup Supervisor & Nginx
# (lihat CARA_HOSTING_AREON.md untuk detail)
```

### **Production Checklist:**
- [ ] Update CORS origins di `main.py`
- [ ] Generate new SECRET_KEY
- [ ] Setup SSL/HTTPS
- [ ] Setup database di production
- [ ] Import database schema
- [ ] Test all endpoints
- [ ] Setup monitoring

**Panduan lengkap:** Baca file `CARA_HOSTING_AREON.md`

---

## 🧪 Testing

### Manual Testing:
```bash
# Test root endpoint
curl http://localhost:8000

# Test login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

### Via Swagger UI:
1. Buka http://localhost:8000/docs
2. Test endpoints langsung dari browser
3. Lihat request/response

---

## 🔄 Update Code

### Development:
```bash
# Edit code
# Save

# Server auto-reload (karena --reload flag)
```

### Production:
```bash
# Update code
git add .
git commit -m "Update feature"
git push

# Railway: auto-deploy
# VPS: SSH dan restart supervisor
supervisorctl restart ppdb-backend
```

---

## 🆘 Troubleshooting

### Database Connection Error:
```
Error: Access denied for user 'root'@'localhost'
```
**Solution:** Check `.env` credentials (DB_HOST, DB_USER, DB_PASS, DB_PORT)

### Port Already in Use:
```
Error: Address already in use
```
**Solution:** 
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux
lsof -i :8000
kill -9 <PID>
```

### Import Error:
```
ModuleNotFoundError: No module named 'fastapi'
```
**Solution:** `pip install -r requirements.txt`

---

## 📞 Support

- **Documentation:** FastAPI Docs - https://fastapi.tiangolo.com
- **Hosting Guide:** `CARA_HOSTING_AREON.md`
- **Quick Deploy:** `QUICK_HOSTING_GUIDE.md`

---

## 📝 Notes

- **Development:** Run dengan `--reload` untuk auto-reload
- **Production:** Run tanpa `--reload` untuk performa lebih baik
- **Database:** Port 3307 (bukan default 3306)
- **CORS:** Update origins di `main.py` untuk production

---

**Version:** 1.0.0  
**Last Updated:** 2026-06-17
