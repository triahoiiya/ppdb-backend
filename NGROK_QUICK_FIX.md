# 🔧 Ngrok Quick Fix - Host Not Allowed

## ❌ Error Yang Muncul:
```
Blocked request. This host ("xxx.ngrok-free.app") is not allowed.
To allow this host, add "xxx.ngrok-free.app" to server.allowedHosts in vite.config.js
```

## ✅ Solusi Sudah Diterapkan

File `vite.config.js` sudah diupdate untuk allow ngrok hosts.

---

## 📝 Langkah-langkah Menjalankan:

### 1. Stop Frontend yang sedang running
Tekan `Ctrl + C` di terminal frontend

### 2. Restart Frontend
```cmd
cd frontend
npm run dev:ngrok
```

**ATAU gunakan batch file:**
```cmd
start-frontend.bat
```

### 3. Jalankan Ngrok
Di terminal baru:
```cmd
ngrok http 5173
```

**ATAU:**
```cmd
start-ngrok-frontend.bat
```

### 4. Buka URL Ngrok
Copy URL yang diberikan ngrok (contoh: `https://abc123.ngrok-free.app`)

**Note:** Akan muncul warning page dari ngrok, klik **"Visit Site"**

---

## 🔍 Verifikasi Config

Pastikan `vite.config.js` sudah berisi:

```javascript
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    host: true,
    port: 5173,
    allowedHosts: [
      '.ngrok-free.app',
      '.ngrok.io',
      '.ngrok.app',
      'localhost',
    ],
    hmr: {
      clientPort: 443,
    },
  },
})
```

---

## 🎯 Testing

1. Buka ngrok URL di browser
2. Klik "Visit Site" di warning page
3. Website PPDB seharusnya muncul normal

---

## ⚠️ Masih Error?

### Solusi 1: Clear Browser Cache
```
Ctrl + Shift + Delete → Clear Cache
```

### Solusi 2: Hard Reload
```
Ctrl + F5
```

### Solusi 3: Restart Semua
1. Stop frontend (Ctrl+C)
2. Stop ngrok (Ctrl+C)
3. Restart frontend: `npm run dev:ngrok`
4. Restart ngrok: `ngrok http 5173`

### Solusi 4: Check Port
Pastikan port 5173 tidak dipakai aplikasi lain:
```cmd
netstat -ano | findstr :5173
```

---

## 📱 Untuk Backend (FastAPI)

Backend tidak perlu config khusus, tapi pastikan CORS sudah allow ngrok URL.

Edit `main.py`:

```python
origins = [
    "http://localhost:5173",
    "https://*.ngrok-free.app",  # Allow all ngrok subdomains
    "*"  # ATAU allow all (development only!)
]
```

Restart backend setelah edit.

---

## 🚀 All-in-One Command

Jalankan dalam 3 terminal berbeda:

**Terminal 1 - Backend:**
```cmd
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Frontend:**
```cmd
cd frontend && npm run dev:ngrok
```

**Terminal 3 - Ngrok:**
```cmd
ngrok http 5173
```

---

## ✨ Success Indicators

- ✅ Vite menampilkan: `Network: use --host to expose`
- ✅ Ngrok menampilkan URL dan status online
- ✅ Browser bisa akses website via ngrok URL
- ✅ Tidak ada error di console

---

## 📞 Masih Stuck?

Check:
1. **Vite Config**: `frontend/vite.config.js` sudah benar
2. **Ngrok Status**: `ngrok http 5173` running tanpa error
3. **Port 5173**: Tidak dipakai aplikasi lain
4. **Firewall**: Allow port 5173 (jika ada firewall)

**Happy Tunneling! 🎉**
