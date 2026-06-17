# ⚡ Quick Commands - Fitur Tag Galeri

## 🚀 Setup & Installation

### First Time Setup
```bash
# Navigate to project directory
cd c:\Users\Triah\OneDrive\Desktop\ppdb1\ppdb

# Create table and insert default data
python create_tag_galeri_table.py
```

**Expected Output:**
```
✓ Tabel tag_galeri berhasil dibuat
✓ Semua tag default berhasil ditambahkan
📋 Tag yang tersedia: 7 tags
```

## 🔧 Development Commands

### Backend

#### Start Backend Server
```bash
cd c:\Users\Triah\OneDrive\Desktop\ppdb1\ppdb
uvicorn app.main:app --reload
```

#### Check Database
```bash
# Using Python
python -c "from app.db.session_admin import engine_admin; from sqlalchemy import text; conn = engine_admin.connect(); result = conn.execute(text('SELECT * FROM tag_galeri')); [print(row) for row in result]"
```

#### Reset Tag Data (Caution!)
```bash
# This will delete all tags and re-insert defaults
python create_tag_galeri_table.py
```

### Frontend

#### Start Frontend Dev Server
```bash
cd c:\Users\Triah\OneDrive\Desktop\ppdb1\ppdb\frontend
npm run dev
```

#### Build for Production
```bash
cd c:\Users\Triah\OneDrive\Desktop\ppdb1\ppdb\frontend
npm run build
```

## 🧪 Testing Commands

### API Testing with cURL

#### Get All Tags
```bash
curl http://localhost:8000/api/konten/tag-galeri
```

#### Create Tag (requires auth token)
```bash
curl -X POST http://localhost:8000/api/konten/tag-galeri ^
  -H "Authorization: Bearer YOUR_TOKEN" ^
  -F "nama=Lapangan" ^
  -F "urutan=8"
```

#### Update Tag (requires auth token)
```bash
curl -X PUT http://localhost:8000/api/konten/tag-galeri/8 ^
  -H "Authorization: Bearer YOUR_TOKEN" ^
  -F "nama=Lapangan Olahraga" ^
  -F "urutan=8"
```

#### Delete Tag (requires auth token)
```bash
curl -X DELETE http://localhost:8000/api/konten/tag-galeri/8 ^
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Database Commands

#### MySQL Direct Access
```bash
# Connect to MySQL
mysql -u root -p

# Use database
USE db_admin;

# View all tags
SELECT * FROM tag_galeri ORDER BY urutan;

# Count tags
SELECT COUNT(*) FROM tag_galeri WHERE is_active = 1;

# View tag with photos count
SELECT t.nama, t.slug, COUNT(g.id) as foto_count
FROM tag_galeri t
LEFT JOIN galeri_sekolah g ON t.slug = g.kategori
GROUP BY t.id
ORDER BY t.urutan;
```

## 📊 Useful SQL Queries

### View All Tags
```sql
SELECT * FROM tag_galeri ORDER BY urutan;
```

### Add New Tag Manually
```sql
INSERT INTO tag_galeri (nama, slug, urutan) 
VALUES ('Aula', 'aula', 8);
```

### Update Tag
```sql
UPDATE tag_galeri 
SET nama = 'Aula Serbaguna', slug = 'aula-serbaguna' 
WHERE id = 8;
```

### Delete Tag
```sql
DELETE FROM tag_galeri WHERE id = 8;
```

### Disable Tag (Soft Delete)
```sql
UPDATE tag_galeri SET is_active = 0 WHERE id = 8;
```

### Enable Tag
```sql
UPDATE tag_galeri SET is_active = 1 WHERE id = 8;
```

### Count Photos per Tag
```sql
SELECT 
    t.nama as tag_name,
    t.slug,
    COUNT(g.id) as total_photos
FROM tag_galeri t
LEFT JOIN galeri_sekolah g ON t.slug = g.kategori
GROUP BY t.id
ORDER BY total_photos DESC;
```

### Find Unused Tags
```sql
SELECT t.* 
FROM tag_galeri t
LEFT JOIN galeri_sekolah g ON t.slug = g.kategori
WHERE g.id IS NULL;
```

### Find Photos without Valid Tag
```sql
SELECT g.* 
FROM galeri_sekolah g
LEFT JOIN tag_galeri t ON g.kategori = t.slug
WHERE t.id IS NULL AND g.kategori != 'umum';
```

## 🔍 Debugging Commands

### Check API Response
```bash
# Windows PowerShell
Invoke-WebRequest -Uri "http://localhost:8000/api/konten/tag-galeri" | Select-Object -ExpandProperty Content | ConvertFrom-Json | ConvertTo-Json -Depth 10
```

### Check Frontend Console
```javascript
// In browser console
// Check if tags are loaded
console.log('Tags:', tags);

// Check active filter
console.log('Active Tab:', activeTab);

// Check filtered galeri
console.log('Filtered:', filtered);
```

### Check Backend Logs
```bash
# Backend logs will show in terminal where uvicorn is running
# Look for:
# - API requests: GET /api/konten/tag-galeri
# - Errors: 500, 404, etc.
```

## 🛠️ Maintenance Commands

### Backup Tag Data
```sql
-- Export to SQL file
mysqldump -u root -p db_admin tag_galeri > tag_galeri_backup.sql
```

### Restore Tag Data
```bash
mysql -u root -p db_admin < tag_galeri_backup.sql
```

### Clean Up Orphaned Photos
```sql
-- Set kategori to 'umum' for photos with invalid tag
UPDATE galeri_sekolah g
LEFT JOIN tag_galeri t ON g.kategori = t.slug
SET g.kategori = 'umum'
WHERE t.id IS NULL AND g.kategori != 'umum';
```

### Reorder Tags
```sql
-- Reset urutan to sequential numbers
SET @row_number = 0;
UPDATE tag_galeri 
SET urutan = (@row_number:=@row_number + 1)
ORDER BY urutan, nama;
```

## 📦 Deployment Commands

### Production Build
```bash
# Backend - no build needed, just ensure dependencies installed
pip install -r requirements.txt

# Frontend
cd frontend
npm run build
```

### Start Production Server
```bash
# Backend
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Frontend (serve build folder with nginx or similar)
```

## 🔐 Security Commands

### Generate New Admin Token
```bash
# Login via API to get new token
curl -X POST http://localhost:8000/api/auth/login ^
  -H "Content-Type: application/json" ^
  -d "{\"username\":\"admin\",\"password\":\"your_password\"}"
```

## 📝 Git Commands

### Commit Changes
```bash
git add .
git commit -m "feat: Add dynamic tag galeri feature"
git push origin main
```

### Create Feature Branch
```bash
git checkout -b feature/tag-galeri
git add .
git commit -m "feat: Add dynamic tag galeri feature"
git push origin feature/tag-galeri
```

## 🎯 Quick Access URLs

### Development
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Admin Login: http://localhost:5173/login
- Kelola Galeri: http://localhost:5173/dashboard/galeri (after login)
- Fasilitas Public: http://localhost:5173/fasilitas

### API Endpoints
- Get Tags: http://localhost:8000/api/konten/tag-galeri
- Create Tag: POST http://localhost:8000/api/konten/tag-galeri
- Update Tag: PUT http://localhost:8000/api/konten/tag-galeri/{id}
- Delete Tag: DELETE http://localhost:8000/api/konten/tag-galeri/{id}

## 💡 Tips

### Quick Test Workflow
```bash
# 1. Start backend
uvicorn app.main:app --reload

# 2. In new terminal, start frontend
cd frontend && npm run dev

# 3. In new terminal, test API
curl http://localhost:8000/api/konten/tag-galeri

# 4. Open browser
start http://localhost:5173/login
```

### Quick Database Check
```bash
# One-liner to check tags
python -c "from app.db.session_admin import engine_admin; from sqlalchemy import text; print([dict(row._mapping) for row in engine_admin.connect().execute(text('SELECT * FROM tag_galeri'))])"
```

---

**Note**: Replace `YOUR_TOKEN` with actual JWT token from login response.
**Note**: Commands are for Windows. For Linux/Mac, adjust accordingly (remove `^` line continuation, use `\` instead).
