# 🔧 Setup Backend dengan Ngrok

## ⚠️ Masalah: Frontend Load tapi Data Tidak Muncul

Frontend sudah bisa diakses via ngrok, tapi data dari backend (foto, konten) tidak muncul karena frontend masih coba connect ke `localhost:8000` yang tidak bisa diakses dari internet.

## ✅ Solusi: Expose Backend Juga dengan Ngrok

---

## 📝 Langkah-langkah

### 1️⃣ Jalankan Backend Ngrok

**Terminal baru (Terminal 3):**
```cmd
ngrok http 8000
```

Anda akan dapat URL seperti:
```
Forwarding    https://abc-xyz-123.ngrok-free.app -> http://localhost:8000
```

**Copy URL HTTPS ini!** (contoh: `https://abc-xyz-123.ngrok-free.app`)

---

### 2️⃣ Update Frontend Environment Variable

Edit file: `frontend/.env`

```env
# Ganti URL ini dengan URL backend ngrok Anda
VITE_API_URL=https://abc-xyz-123.ngrok-free.app/api
```

**PENTING:** Tambahkan `/api` di akhir URL!

---

### 3️⃣ Restart Frontend

Stop frontend (Ctrl+C) dan jalankan lagi:
```cmd
cd frontend
npm run dev -- --host 0.0.0.0
```

---

### 4️⃣ Refresh Browser

Buka URL frontend ngrok Anda dan tekan `Ctrl + F5` (hard refresh)

Data seharusnya sudah muncul! 🎉

---

## 🎯 Setup Lengkap (4 Terminal)

### Terminal 1 - Backend FastAPI
```cmd
cd c:\Users\Triah\OneDrive\Desktop\ppdb1\ppdb
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Terminal 2 - Frontend React
```cmd
cd c:\Users\Triah\OneDrive\Desktop\ppdb1\ppdb\frontend
npm run dev -- --host 0.0.0.0
```

### Terminal 3 - Ngrok Backend
```cmd
ngrok http 8000
```
**→ Copy URL backend**

### Terminal 4 - Ngrok Frontend
```cmd
ngrok http 5173
```
**→ Copy URL frontend**

---

## 📝 Checklist

- [ ] Backend running di `localhost:8000`
- [ ] Frontend running di `localhost:5173`
- [ ] Ngrok backend running → dapat URL: `https://backend-xxx.ngrok-free.app`
- [ ] Ngrok frontend running → dapat URL: `https://frontend-yyy.ngrok-free.app`
- [ ] File `.env` sudah update dengan backend ngrok URL
- [ ] Frontend sudah restart setelah update `.env`
- [ ] CORS di `main.py` sudah allow ngrok domains
- [ ] Backend sudah restart setelah update CORS

---

## 🔍 Verifikasi

### Cek Backend Accessible

Buka di browser:
```
https://backend-xxx.ngrok-free.app/docs
```

Harus muncul Swagger API docs (klik "Visit Site" di warning ngrok)

### Cek Frontend Bisa Connect ke Backend

1. Buka frontend ngrok URL
2. Tekan `F12` (Developer Tools)
3. Tab **Network**
4. Refresh halaman
5. Lihat request ke `/api/...` 
6. Harus **status 200** (sukses)

---

## 🚨 Troubleshooting

### Problem: CORS Error di Console

**Error:**
```
Access to fetch at 'https://backend.ngrok...' from origin 'https://frontend.ngrok...' 
has been blocked by CORS policy
```

**Solusi:**
1. Cek `main.py` sudah update `origins` dengan wildcard ngrok
2. Restart backend
3. Clear browser cache (Ctrl+Shift+Delete)

### Problem: Foto Tidak Muncul

Foto menggunakan URL hardcoded `http://localhost:8000`.

**Solusi Temporary:**
Files yang perlu update hardcoded `API_BASE`:
- `frontend/src/pages/Beranda.jsx`
- `frontend/src/pages/ProfilSekolah.jsx`
- `frontend/src/pages/StrukturGuru.jsx`
- dll.

Ganti:
```javascript
const API_BASE = 'http://localhost:8000';
```

Dengan:
```javascript
const API_BASE = import.meta.env.VITE_API_URL?.replace('/api', '') || 'http://localhost:8000';
```

### Problem: URL Ngrok Berubah Setiap Restart

**Normal!** Free plan ngrok memberikan random URL.

**Solusi:**
- **Paid Plan** ($10/bulan): dapat custom domain tetap
- **Atau**: setiap restart ngrok, update `.env` dengan URL baru

---

## 💡 Tips Production

Untuk production, jangan pakai ngrok. Gunakan:

1. **VPS/Cloud Hosting:**
   - DigitalOcean ($6/bulan)
   - AWS EC2
   - Google Cloud

2. **PaaS:**
   - Heroku
   - Railway.app
   - Render.com

3. **Domain & SSL:**
   - Beli domain di Namecheap/Cloudflare
   - Free SSL dengan Let's Encrypt

---

## 📊 Monitoring

**Ngrok Inspector:**
```
http://localhost:4040
```

Ini akan show semua HTTP requests yang masuk via ngrok. Berguna untuk debugging!

---

**Happy Hosting! 🚀**
