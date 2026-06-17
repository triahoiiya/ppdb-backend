# 🚀 Quick Reference - Black Box Testing PPDB

## 📖 Dokumen Mana yang Harus Dibuka?

### 🆕 Tester Baru?
```
START HERE → README_TESTING.md
```

### ⚡ Butuh Quick Test?
```
→ QUICK_TESTING_CHECKLIST.md (15-25 menit)
```

### 📋 Butuh Full Test?
```
→ BLACK_BOX_TESTING.md (4-6 jam)
```

### 📊 Butuh Buat Laporan?
```
→ BLACK_BOX_TESTING_SUMMARY.md (30-60 menit)
```

### 📚 Butuh Panduan?
```
→ TESTING_GUIDE.md (15 menit baca)
```

---

## ⚡ Quick Commands

### Setup Environment
```bash
# Backend
cd ppdb
uvicorn main:app --reload

# Frontend (terminal baru)
cd frontend
npm run dev
```

### URLs
- Frontend: http://localhost:5173
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Dashboard: http://localhost:5173/dashboard

### Test Credentials
- Username: `admin`
- Password: `admin123`

---

## 📊 Test Statistics

| Metric | Value |
|--------|-------|
| Total Dokumen | 5 |
| Total Test Cases | 156 |
| Total Modules | 15 |
| Quick Test Time | 15-25 menit |
| Full Test Time | 4-6 jam |
| Report Time | 30-60 menit |

---

## 🎯 Testing Scenarios

### Scenario 1: Before Release
```
Setup (30') → Quick Test (15-25') → Full Test (4-6h) → Report (30-60')
Total: 1-2 hari
```

### Scenario 2: After Bug Fix
```
Quick Test (15-25') → Regression Test (30-60') → Update Doc (10')
Total: 1-2 jam
```

### Scenario 3: Daily Testing
```
Quick Test (15-25')
Total: 15-25 menit
```

---

## 📋 15 Modules Tested

| No | Module | Test Cases |
|----|--------|------------|
| 1 | Autentikasi | 10 |
| 2 | Pendaftaran Siswa | 17 |
| 3 | Kelola Tag Galeri | 13 |
| 4 | Galeri Sekolah | 14 |
| 5 | Halaman Fasilitas | 14 |
| 6 | Kelola Guru | 13 |
| 7 | Kelola Ekstrakurikuler | 11 |
| 8 | Kelola Konten | 7 |
| 9 | Dashboard Admin | 9 |
| 10 | Cek Hasil | 6 |
| 11 | Navigasi & UI | 7 |
| 12 | Responsiveness | 8 |
| 13 | Performance & Security | 10 |
| 14 | Error Handling | 9 |
| 15 | Browser Compatibility | 8 |
| | **TOTAL** | **156** |

---

## 🐛 Bug Severity

| Level | Deskripsi | Action |
|-------|-----------|--------|
| 🔴 High | Critical, blocker | Fix immediately |
| 🟡 Medium | Important, workaround available | Fix this sprint |
| 🟢 Low | Minor, cosmetic | Fix next sprint |

---

## ✅ Quick Checklist

### Before Testing:
- [ ] Environment setup
- [ ] Database backup
- [ ] Test data ready
- [ ] Browser updated

### During Testing:
- [ ] Follow test cases
- [ ] Document all results
- [ ] Screenshot bugs
- [ ] Note reproduction steps

### After Testing:
- [ ] Calculate pass/fail %
- [ ] Fill summary report
- [ ] Submit to PM
- [ ] Update documentation

---

## 🛠️ Recommended Tools

- **Browser**: Chrome DevTools (F12)
- **Screenshot**: Lightshot, Snipping Tool
- **API Test**: Postman
- **Bug Track**: Jira, GitHub Issues

---

## 📞 Quick Contact

- Email: [email@example.com]
- Slack: #ppdb-testing
- GitHub: [URL]

---

**Print this page for quick reference! 📄**

---

**Version:** 1.0  
**Date:** 25 Mei 2026
