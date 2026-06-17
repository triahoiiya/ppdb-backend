# Setup React Frontend untuk PPDB

## 1. Install React dengan Vite

```bash
npm create vite@latest frontend -- --template react
cd frontend
npm install
```

## 2. Install Dependencies

```bash
npm install axios react-router-dom
```

## 3. Struktur Folder

```
frontend/
├── src/
│   ├── components/
│   │   ├── Navbar.jsx
│   │   ├── Footer.jsx
│   │   └── Hero.jsx
│   ├── pages/
│   │   ├── Beranda.jsx
│   │   ├── PPDB.jsx
│   │   ├── Login.jsx
│   │   └── Dashboard.jsx
│   ├── services/
│   │   └── api.js
│   ├── App.jsx
│   └── main.jsx
├── package.json
└── vite.config.js
```

## 4. File: src/services/api.js

```javascript
import axios from 'axios';

const API_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authAPI = {
  login: (credentials) => api.post('/auth/login', credentials),
  register: (data) => api.post('/auth/register', data),
};

export const siswaAPI = {
  getAll: () => api.get('/siswa'),
  getById: (id) => api.get(`/siswa/${id}`),
  create: (data) => api.post('/siswa', data),
  update: (id, data) => api.put(`/siswa/${id}`, data),
  delete: (id) => api.delete(`/siswa/${id}`),
};

export default api;
```

## 5. File: src/App.jsx

```javascript
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Beranda from './pages/Beranda';
import PPDB from './pages/PPDB';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Beranda />} />
        <Route path="/ppdb" element={<PPDB />} />
        <Route path="/login" element={<Login />} />
        <Route path="/dashboard" element={<Dashboard />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
```

## 6. File: src/pages/Beranda.jsx

```javascript
import { useEffect, useState } from 'react';
import Navbar from '../components/Navbar';
import Hero from '../components/Hero';
import Footer from '../components/Footer';

function Beranda() {
  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <Hero />
      
      {/* About Section */}
      <section className="py-20 px-8 bg-white">
        <div className="max-w-6xl mx-auto grid md:grid-cols-2 gap-12">
          <div>
            <span className="text-gold text-sm font-bold uppercase tracking-wider">
              Tentang Kami
            </span>
            <h2 className="text-4xl font-bold mt-4 mb-6">
              Sekolah Terbaik dengan Tradisi <em className="text-gold">Keunggulan</em>
            </h2>
            <p className="text-gray-600 mb-4">
              SMA Nusantara berdiri sejak 1984, menjadi salah satu sekolah menengah atas 
              terkemuka yang konsisten melahirkan alumni berprestasi.
            </p>
            <button className="mt-6 bg-gold text-navy px-6 py-3 rounded-lg font-semibold">
              Selengkapnya →
            </button>
          </div>
          <div className="bg-navy rounded-2xl h-96 flex items-center justify-center">
            <span className="text-white/20">Foto Sekolah</span>
          </div>
        </div>
      </section>
      
      <Footer />
    </div>
  );
}

export default Beranda;
```

## 7. File: src/pages/Login.jsx

```javascript
import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { authAPI } from '../services/api';

function Login() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleLogin = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const response = await authAPI.login({ username, password });
      localStorage.setItem('token', response.data.access_token);
      navigate('/dashboard');
    } catch (err) {
      setError('Username atau password salah');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50">
      <div className="max-w-md w-full bg-white rounded-2xl shadow-lg p-8">
        <h2 className="text-2xl font-bold mb-6">Login Admin</h2>
        
        {error && (
          <div className="bg-red-50 text-red-600 p-3 rounded-lg mb-4">
            {error}
          </div>
        )}
        
        <form onSubmit={handleLogin}>
          <div className="mb-4">
            <label className="block text-sm font-medium mb-2">Username</label>
            <input
              type="text"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              className="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-gold"
              required
            />
          </div>
          
          <div className="mb-6">
            <label className="block text-sm font-medium mb-2">Password</label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-gold"
              required
            />
          </div>
          
          <button
            type="submit"
            disabled={loading}
            className="w-full bg-navy text-white py-3 rounded-lg font-semibold hover:bg-navy/90 disabled:opacity-50"
          >
            {loading ? 'Loading...' : 'Masuk'}
          </button>
        </form>
      </div>
    </div>
  );
}

export default Login;
```

## 8. Tailwind CSS Setup (Optional)

```bash
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

Edit `tailwind.config.js`:
```javascript
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        navy: '#0b1929',
        gold: '#c8a554',
      },
    },
  },
  plugins: [],
}
```

Edit `src/index.css`:
```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

## 9. Run Development

Terminal 1 (Backend):
```bash
uvicorn main:app --reload
```

Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

## 10. Build for Production

```bash
cd frontend
npm run build
```

Deploy:
- Frontend: Vercel (gratis)
- Backend: Railway (gratis tier)
