# Dashboard API Integration Guide

## Status Saat Ini

### ✅ Yang Sudah Benar:
1. **api.js** - Sudah ada fungsi `siswaAPI.getAll()` untuk mengambil data siswa
2. **Dashboard.jsx** - Sudah ada struktur UI yang bagus
3. **Backend API** - Endpoint `/api/siswa` dan `/api/siswa/statistics` sudah berfungsi

### ❌ Yang Perlu Diperbaiki:
Dashboard masih menggunakan data hardcoded (dummy data), belum mengambil dari API

## Cara Integrasi

### 1. Update Dashboard.jsx - Tambahkan State untuk Data Real

```javascript
import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { authAPI, siswaAPI } from '../services/api';
import api from '../services/api';
import '../styles/dashboard.css';

function Dashboard() {
  const navigate = useNavigate();
  const [currentDate, setCurrentDate] = useState('');
  
  // State untuk data real dari API
  const [statistics, setStatistics] = useState({
    total: 0,
    verified: 0,
    pending: 0,
    rejected: 0
  });
  const [siswaList, setSiswaList] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [currentPage, setCurrentPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const [totalData, setTotalData] = useState(0);

  useEffect(() => {
    const token = localStorage.getItem('token');
    if (!token) {
      navigate('/login');
      return;
    }

    const date = new Date();
    const options = { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' };
    setCurrentDate(date.toLocaleDateString('id-ID', options));

    // Load data dari API
    loadStatistics();
    loadSiswaList();
  }, [navigate, currentPage, searchQuery]);

  const loadStatistics = async () => {
    try {
      const response = await api.get('/siswa/statistics');
      setStatistics(response.data);
    } catch (error) {
      console.error('Error loading statistics:', error);
    }
  };

  const loadSiswaList = async () => {
    try {
      setLoading(true);
      const response = await siswaAPI.getAll({
        page: currentPage,
        per_page: 10,
        search: searchQuery
      });
      setSiswaList(response.data.data);
      setTotalPages(response.data.total_pages);
      setTotalData(response.data.total);
    } catch (error) {
      console.error('Error loading siswa list:', error);
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    if (!dateString) return '-';
    const date = new Date(dateString);
    return date.toLocaleDateString('id-ID', { day: '2-digit', month: 'short', year: 'numeric' });
  };

  const getStatusBadge = (status) => {
    const statusMap = {
      'pending': { class: 'bs-pending', label: 'Pending' },
      'verified': { class: 'bs-verified', label: 'Diverifikasi' },
      'rejected': { class: 'bs-rejected', label: 'Ditolak' }
    };
    return statusMap[status] || { class: 'bs-pending', label: status };
  };

  const handleSearch = (e) => {
    setSearchQuery(e.target.value);
    setCurrentPage(1);
  };

  const handlePageChange = (page) => {
    setCurrentPage(page);
  };

  // ... rest of component
}
```

### 2. Update Stat Cards - Gunakan Data Real

Ganti hardcoded numbers dengan data dari state:

```javascript
{/* STAT CARDS */}
<div className="stats-grid">
  <div className="stat-card">
    <div className="stat-top">
      <div className="stat-icon si-blue">
        {/* icon */}
      </div>
      <span className="stat-trend trend-up">+8%</span>
    </div>
    <div className="stat-num">{statistics.total}</div>
    <div className="stat-label">Total Pendaftar</div>
  </div>

  <div className="stat-card">
    <div className="stat-top">
      <div className="stat-icon si-green">
        {/* icon */}
      </div>
      <span className="stat-trend trend-up">+3</span>
    </div>
    <div className="stat-num">{statistics.verified}</div>
    <div className="stat-label">Sudah Diverifikasi</div>
  </div>

  <div className="stat-card">
    <div className="stat-top">
      <div className="stat-icon si-amber">
        {/* icon */}
      </div>
      <span className="stat-trend" style={{color: '#6b7280'}}>aktif</span>
    </div>
    <div className="stat-num">{statistics.pending}</div>
    <div className="stat-label">Menunggu Verifikasi</div>
  </div>

  <div className="stat-card">
    <div className="stat-top">
      <div className="stat-icon si-red">
        {/* icon */}
      </div>
      <span className="stat-trend trend-down">{statistics.rejected}</span>
    </div>
    <div className="stat-num">{statistics.rejected}</div>
    <div className="stat-label">Ditolak</div>
  </div>
</div>
```

### 3. Update Table - Gunakan Data Real

Ganti hardcoded table rows dengan data dari API:

```javascript
<table>
  <thead>
    <tr>
      <th>Nama Lengkap</th>
      <th>NISN</th>
      <th>Jenis Kelamin</th>
      <th>Tgl Daftar</th>
      <th>Status</th>
      <th>Aksi</th>
    </tr>
  </thead>
  <tbody>
    {loading ? (
      <tr>
        <td colSpan="6" style={{textAlign: 'center', padding: '40px'}}>
          Loading...
        </td>
      </tr>
    ) : siswaList.length === 0 ? (
      <tr>
        <td colSpan="6" style={{textAlign: 'center', padding: '40px'}}>
          Tidak ada data
        </td>
      </tr>
    ) : (
      siswaList.map((siswa) => {
        const statusBadge = getStatusBadge(siswa.status);
        return (
          <tr key={siswa.id}>
            <td className="td-name">{siswa.nama_lengkap}</td>
            <td className="td-muted">{siswa.nisn}</td>
            <td>{siswa.jenis_kelamin === 'L' ? 'Laki-laki' : 'Perempuan'}</td>
            <td className="td-muted">{formatDate(siswa.tanggal_daftar)}</td>
            <td>
              <span className={`badge-status ${statusBadge.class}`}>
                {statusBadge.label}
              </span>
            </td>
            <td>
              <button 
                className="action-btn"
                onClick={() => navigate(`/siswa/${siswa.id}`)}
              >
                Detail
              </button>
            </td>
          </tr>
        );
      })
    )}
  </tbody>
</table>
```

### 4. Update Search Box - Tambahkan Event Handler

```javascript
<div className="search-box">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
    <circle cx="11" cy="11" r="8"/>
    <line x1="21" y1="21" x2="16.65" y2="16.65"/>
  </svg>
  <input 
    type="text" 
    placeholder="Cari nama / NISN..." 
    value={searchQuery}
    onChange={handleSearch}
  />
</div>
```

### 5. Update Pagination - Tambahkan Event Handler

```javascript
<div className="table-footer">
  <span>Menampilkan {siswaList.length} dari {totalData} data</span>
  <div className="pagination">
    {[...Array(totalPages)].map((_, index) => (
      <div 
        key={index + 1}
        className={`page-btn ${currentPage === index + 1 ? 'active' : ''}`}
        onClick={() => handlePageChange(index + 1)}
      >
        {index + 1}
      </div>
    ))}
  </div>
</div>
```

### 6. Update Nav Badge - Gunakan Data Real

```javascript
<div className="nav-item">
  {/* icon */}
  Data Pendaftar
  <span className="nav-badge">{statistics.total}</span>
</div>
<div className="nav-item">
  {/* icon */}
  Verifikasi
  <span className="nav-badge">{statistics.pending}</span>
</div>
```

## Testing

1. Login ke dashboard: http://localhost:5173/dashboard
2. Credentials: username=`admin`, password=`admin123`
3. Dashboard akan menampilkan:
   - Statistics cards dengan data real
   - Table dengan data siswa dari database
   - Search berfungsi
   - Pagination berfungsi

## API Endpoints yang Digunakan

- `GET /api/siswa/statistics` - Untuk stat cards
- `GET /api/siswa?page=1&per_page=10&search=query` - Untuk table data
- `POST /api/auth/login` - Untuk login

## Catatan

- Data siswa sekarang tersimpan di tabel normalized (siswa, alamat, orang_tua, wali, prestasi)
- API sudah mengembalikan data dengan benar
- Frontend hanya perlu update untuk menggunakan data real dari API
