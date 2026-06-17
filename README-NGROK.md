# 🚀 Quick Start: Hosting PPDB dengan Ngrok

## 🎯 Super Quick Start (3 Langkah)

### 1. Install Ngrok (Sekali Aja)
```cmd
# Download dari: https://ngrok.com/download
# Extract dan jalankan:
ngrok config add-authtoken YOUR_TOKEN_HERE
```
Dapat token dari: https://dashboard.ngrok.com

---

### 2. Restart Frontend (Wajib!)
Stop frontend yang sedang running (Ctrl+C), lalu:

```cmd
cd frontend
npm run dev:ngrok
```

---

### 3. Jalankan Ngrok
Terminal baru:
```cmd
ngrok http 5173
```

Copy URL yang muncul (contoh: `https://abc123.ngrok-free.app`)
Share ke teman/klien! ✨

---

## 🎁 Lebih Mudah: Gunakan Batch File

### Jalankan Semua Sekaligus:
```cmd
START-ALL-NGROK.bat
```

Ini akan otomatis:
- ✅ Start backend (port 8000)
- ✅ Start frontend (port 5173)  
- ✅ Start ngrok tunnel

---

## ⚠️ Error "Host Not Allowed"?

Sudah fixed! Tapi kalau masih muncul:

1. **Stop frontend** (Ctrl+C)
2. **Restart dengan:**
   ```cmd
   cd frontend
   npm run dev:ngrok
   ```
3. **Buka ngrok URL lagi**

---

## 📝 File-file Penting

- `vite.config.js` - Sudah diupdate untuk allow ngrok
- `start-frontend.bat` - Start frontend mode ngrok
- `start-ngrok-frontend.bat` - Start ngrok tunnel
- `START-ALL-NGROK.bat` - Start semuanya sekaligus

---

## 🌐 URL Yang Anda Dapat

Setelah running ngrok:

```
Backend (Local):   http://localhost:8000
Frontend (Local):  http://localhost:5173
Frontend (Public): https://xxxx.ngrok-free.app  ← Share ini!
```

---

## 💡 Tips

1. **Warning Page Ngrok**: Normal! Klik "Visit Site"
2. **URL Berubah**: Ya, setiap restart ngrok (free plan)
3. **Session Timeout**: 2 jam, restart ngrok
4. **Monitor Traffic**: http://localhost:4040 (ngrok inspector)

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| Host not allowed | `npm run dev:ngrok` (bukan `npm run dev`) |
| Port sudah dipakai | Tutup aplikasi yang pakai port 5173 |
| Ngrok expired | Restart ngrok (`Ctrl+C` dan run lagi) |
| Backend error CORS | Update `origins` di `main.py` dengan `"*"` |

---

## 📚 Dokumentasi Lengkap

Untuk panduan detail, baca:
- `NGROK_SETUP.md` - Setup lengkap
- `NGROK_QUICK_FIX.md` - Troubleshooting errors

---

**Selamat Hosting! 🎊**
