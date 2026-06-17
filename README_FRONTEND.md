# ⚛️ PPDB Frontend - React

> Frontend website untuk Sistem PPDB Online

---

## 📁 Struktur Project

```
ppdb-frontend/
├── src/
│   ├── components/   # Reusable components
│   ├── pages/        # Page components
│   │   ├── Home.jsx
│   │   ├── Pendaftaran.jsx
│   │   ├── Dashboard.jsx
│   │   └── ...
│   ├── assets/       # Images, icons
│   ├── App.jsx       # Main app
│   └── main.jsx      # Entry point
├── public/           # Static files
├── package.json      # Dependencies
├── vite.config.js    # Vite config
├── tailwind.config.js # Tailwind config
├── .env              # Environment variables
└── README.md         # This file
```

---

## 🚀 Quick Start (Development)

### 1. Install Dependencies
```bash
npm install
```

### 2. Setup Environment
Edit file `.env`:
```env
# Development (local backend)
VITE_API_URL=http://localhost:8000/api

# Production (sesuaikan dengan backend URL)
# VITE_API_URL=https://api.ppdb-sekolah.com/api
```

### 3. Run Development Server
```bash
# Windows
START-FRONTEND.bat

# atau manual
npm run dev
```

### 4. Open Browser
```
http://localhost:5173
```

---

## 🎨 Tech Stack

| Library | Version | Purpose |
|---------|---------|---------|
| **React** | 19 | UI library |
| **Vite** | 8 | Build tool & dev server |
| **Tailwind CSS** | 4 | Styling |
| **React Router** | 7 | Routing |
| **Axios** | Latest | HTTP client |

---

## 📄 Pages

### **Public Pages:**
- `/` - Homepage
- `/pendaftaran` - Form pendaftaran siswa (multi-step)
- `/cek-hasil` - Cek hasil seleksi
- `/login` - Login admin

### **Admin Pages (Require Auth):**
- `/dashboard` - Dashboard admin
- `/dashboard/verifikasi` - Verifikasi pendaftaran
- `/dashboard/siswa` - List semua siswa
- `/dashboard/jadwal` - Kelola jadwal PPDB
- `/dashboard/pengumuman` - Kelola pengumuman
- `/dashboard/konten` - Kelola konten website
- `/dashboard/rekap` - Laporan & statistik

---

## 🔧 Environment Variables

File: `.env`

```env
# Backend API URL
VITE_API_URL=http://localhost:8000/api
```

**Notes:**
- Prefix `VITE_` wajib untuk Vite
- URL **TANPA** trailing slash
- Untuk production, ganti dengan URL backend production

---

## 🎨 Styling with Tailwind CSS

### Tailwind Classes Used:
```jsx
// Buttons
className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700"

// Forms
className="border border-gray-300 px-3 py-2 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"

// Cards
className="bg-white rounded-lg shadow-lg p-6"

// Grid
className="grid grid-cols-1 md:grid-cols-2 gap-4"
```

### Custom Styles:
- File CSS: `src/index.css`
- Tailwind config: `tailwind.config.js`

---

## 🌐 API Integration

### Axios Setup:
```javascript
import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL;

// GET request
const response = await axios.get(`${API_URL}/siswa`);

// POST request with data
const response = await axios.post(`${API_URL}/siswa/register`, data);

// POST with auth token
const token = localStorage.getItem('token');
const response = await axios.post(
  `${API_URL}/siswa`,
  data,
  { headers: { Authorization: `Bearer ${token}` } }
);
```

### Error Handling:
```javascript
try {
  const response = await axios.post(API_URL + '/login', data);
  // Success
} catch (error) {
  if (error.response) {
    // Backend returned error
    console.error(error.response.data);
  } else {
    // Network error
    console.error('Network error');
  }
}
```

---

## 🔐 Authentication Flow

### Login:
```javascript
// 1. User submit login form
const response = await axios.post(API_URL + '/auth/login', {
  username: 'admin',
  password: 'admin123'
});

// 2. Save token to localStorage
localStorage.setItem('token', response.data.token);

// 3. Redirect to dashboard
navigate('/dashboard');
```

### Protected Routes:
```javascript
// Check token exists
const token = localStorage.getItem('token');
if (!token) {
  navigate('/login');
}
```

### Logout:
```javascript
localStorage.removeItem('token');
navigate('/login');
```

---

## 📝 Form Validation

### Real-time Validation:
```javascript
// NIK - only digits
const handleNIKChange = (e) => {
  const value = e.target.value.replace(/\D/g, ''); // Remove non-digits
  setForm({ ...form, nik: value });
};

// Nama - only letters
const handleNamaChange = (e) => {
  const value = e.target.value.replace(/[^a-zA-Z\s.\']/g, '');
  setForm({ ...form, nama: value });
};
```

### Submit Validation:
```javascript
const validateForm = () => {
  const errors = {};
  
  if (!form.nik || form.nik.length !== 16) {
    errors.nik = 'NIK harus 16 digit';
  }
  
  if (!form.nama || form.nama.length < 3) {
    errors.nama = 'Nama minimal 3 karakter';
  }
  
  return errors;
};
```

---

## 🏗️ Build for Production

### 1. Update Environment
```env
# .env
VITE_API_URL=https://api.ppdb-sekolah.com/api
```

### 2. Build
```bash
npm run build
```

Output: `dist/` folder berisi:
```
dist/
├── index.html
├── assets/
│   ├── index-[hash].js
│   ├── index-[hash].css
│   └── ...
└── ...
```

### 3. Test Build Locally
```bash
npm run preview
# Open: http://localhost:4173
```

---

## 🚀 Deployment

### **Option 1: Vercel (Cloud)** ⭐ Rekomendasi
```bash
# Push ke GitHub
git init
git add .
git commit -m "Initial commit"
git push

# Deploy di Vercel
1. Login vercel.com
2. Import project dari GitHub
3. Set Root Directory: . (atau kosong)
4. Deploy otomatis!
```

**Result:** `https://ppdb-sekolah.vercel.app`

---

### **Option 2: Shared Hosting (Areon/Niagahoster)**

**Via FTP (FileZilla):**
```
1. Build: npm run build
2. Connect FTP ke hosting
3. Upload semua isi folder dist/ ke public_html/
4. Upload file .htaccess
5. Done!
```

**File .htaccess (untuk React Router):**
```apache
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteBase /
  RewriteRule ^index\.html$ - [L]
  RewriteCond %{REQUEST_FILENAME} !-f
  RewriteCond %{REQUEST_FILENAME} !-d
  RewriteRule . /index.html [L]
</IfModule>
```

---

### **Option 3: Netlify**
```bash
# Install Netlify CLI
npm install -g netlify-cli

# Deploy
netlify deploy --prod --dir=dist
```

---

## 🔄 Update Code

### Development:
```bash
# Edit code
# Save

# Vite auto-reload di browser (HMR - Hot Module Replacement)
```

### Production:
```bash
# Update code
npm run build

# Vercel: git push → auto-deploy
# Shared Hosting: Upload dist/ via FTP
```

---

## 🆘 Troubleshooting

### Port Already in Use:
```
Error: Port 5173 is already in use
```
**Solution:** 
```bash
# Kill process
netstat -ano | findstr :5173
taskkill /PID <PID> /F

# atau run di port lain
npm run dev -- --port 3000
```

### CORS Error:
```
Access to XMLHttpRequest blocked by CORS policy
```
**Solution:** Backend harus allow frontend origin di `main.py`
```python
origins = [
    "http://localhost:5173",
    "https://ppdb-sekolah.vercel.app",
]
```

### 404 on Refresh (Production):
```
Page works, but 404 when refresh
```
**Solution:** Upload `.htaccess` file ke hosting

### API Connection Error:
```
Network Error / Failed to fetch
```
**Solution:**
1. Check `.env` - VITE_API_URL benar?
2. Check backend running?
3. Check CORS di backend?

### Build Error:
```
Error: Cannot find module
```
**Solution:** 
```bash
rm -rf node_modules package-lock.json
npm install
npm run build
```

---

## 📊 Performance Optimization

### Already Implemented:
- ✅ **Vite** - Fast HMR & optimized build
- ✅ **Tailwind CSS** - Purge unused CSS
- ✅ **Code Splitting** - Dynamic imports
- ✅ **Image Optimization** - Lazy loading

### Can Add:
- [ ] **React.lazy()** - Component lazy loading
- [ ] **useMemo/useCallback** - Prevent re-renders
- [ ] **Image CDN** - Serve images from CDN
- [ ] **Service Worker** - Offline support

---

## 🎨 Customization

### Colors (Tailwind):
```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: '#3B82F6',   // blue-600
        secondary: '#10B981', // green-500
      }
    }
  }
}
```

### Logo & Images:
```
src/assets/
├── logo.png      ← Replace dengan logo sekolah
├── hero.jpg      ← Replace dengan foto sekolah
└── ...
```

---

## 📞 Support

- **React Docs:** https://react.dev
- **Vite Docs:** https://vitejs.dev
- **Tailwind Docs:** https://tailwindcss.com
- **Hosting Guide:** `CARA_HOSTING_AREON.md`

---

## 📝 Notes

- **Dev Server:** Port 5173 (Vite default)
- **API URL:** Must start with `VITE_` prefix
- **Build Output:** `dist/` folder
- **HMR:** Auto-reload saat save file

---

## 🌟 Features

- ✅ Responsive design (mobile-friendly)
- ✅ Multi-step form pendaftaran
- ✅ Real-time validation
- ✅ Admin dashboard
- ✅ JWT authentication
- ✅ File upload (foto, dokumen)
- ✅ Dark mode ready (bisa ditambahkan)

---

**Version:** 1.0.0  
**Last Updated:** 2026-06-17
