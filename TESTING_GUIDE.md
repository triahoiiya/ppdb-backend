# 📚 Panduan Testing - Sistem PPDB

## 🎯 Tujuan Dokumen

Dokumen ini adalah panduan lengkap untuk melakukan testing pada Sistem PPDB. Dokumen ini mencakup:
- Penjelasan tentang Black Box Testing
- Cara menggunakan dokumen testing
- Alur testing yang direkomendasikan
- Tips dan best practices

---

## 📖 Daftar Dokumen Testing

### 1. **BLACK_BOX_TESTING.md** (Dokumen Utama)
**Deskripsi:** Dokumen lengkap berisi 156 test case untuk semua fitur sistem PPDB.

**Isi:**
- 15 kategori testing
- Test case detail dengan input dan expected output
- Checkbox untuk tracking hasil testing
- Template untuk dokumentasi bug

**Kapan Digunakan:** Untuk full testing sebelum release atau setelah major update.

**Estimasi Waktu:** 4-6 jam

---

### 2. **BLACK_BOX_TESTING_SUMMARY.md** (Laporan Ringkasan)
**Deskripsi:** Template laporan ringkasan hasil testing.

**Isi:**
- Executive summary
- Rekapitulasi hasil testing per module
- Daftar bug yang ditemukan
- Rekomendasi perbaikan
- Sign off section

**Kapan Digunakan:** Setelah selesai melakukan full testing, untuk membuat laporan ke stakeholder.

**Estimasi Waktu:** 30-60 menit untuk mengisi

---

### 3. **QUICK_TESTING_CHECKLIST.md** (Quick Test)
**Deskripsi:** Checklist cepat untuk smoke test dan sanity check.

**Isi:**
- Smoke test (5 menit)
- Functional test core features (10 menit)
- UI/UX quick check (5 menit)
- Error handling check (3 menit)
- Security quick check (2 menit)

**Kapan Digunakan:** 
- Sebelum full testing (untuk memastikan sistem bisa ditest)
- Setelah bug fix (untuk verifikasi cepat)
- Daily testing untuk development

**Estimasi Waktu:** 15-25 menit

---

### 4. **TESTING_GUIDE.md** (Dokumen Ini)
**Deskripsi:** Panduan lengkap cara melakukan testing.

**Isi:**
- Penjelasan dokumen testing
- Alur testing yang direkomendasikan
- Tips dan best practices
- FAQ

---

## 🔄 Alur Testing yang Direkomendasikan

### Scenario 1: Testing Sebelum Release

```
1. Persiapan (30 menit)
   ├─ Setup environment testing
   ├─ Backup database
   ├─ Siapkan test data
   └─ Review dokumentasi fitur

2. Quick Test (15-25 menit)
   ├─ Gunakan QUICK_TESTING_CHECKLIST.md
   ├─ Lakukan smoke test
   └─ Jika FAIL → report bug, tunggu fix, ulangi

3. Full Black Box Testing (4-6 jam)
   ├─ Gunakan BLACK_BOX_TESTING.md
   ├─ Test semua 156 test case
   ├─ Dokumentasikan setiap bug yang ditemukan
   └─ Screenshot bug untuk evidence

4. Laporan (30-60 menit)
   ├─ Isi BLACK_BOX_TESTING_SUMMARY.md
   ├─ Hitung persentase pass/fail
   ├─ Buat rekomendasi
   └─ Submit laporan ke PM

5. Bug Fixing & Regression Test
   ├─ Development team fix bugs
   ├─ Ulangi test case yang fail
   └─ Pastikan fix tidak break fitur lain

6. Final Sign Off
   ├─ Review hasil testing
   ├─ Get approval dari PM
   └─ Ready for release
```

**Total Estimasi:** 1-2 hari kerja

---

### Scenario 2: Testing Setelah Bug Fix

```
1. Review Bug Report (5 menit)
   └─ Pahami bug yang sudah diperbaiki

2. Quick Test (15 menit)
   ├─ Gunakan QUICK_TESTING_CHECKLIST.md
   └─ Fokus pada area yang diperbaiki

3. Regression Test (30-60 menit)
   ├─ Test fitur yang diperbaiki
   ├─ Test fitur terkait
   └─ Pastikan tidak ada side effect

4. Update Dokumentasi (10 menit)
   ├─ Update status bug di laporan
   └─ Catat hasil regression test
```

**Total Estimasi:** 1-2 jam

---

### Scenario 3: Daily Testing (Development)

```
1. Quick Smoke Test (5 menit)
   ├─ Login admin
   ├─ Test fitur yang baru dikembangkan
   └─ Logout

2. Functional Test (10 menit)
   └─ Test core features yang sering digunakan

3. Report Issues (5 menit)
   └─ Report bug ke developer via Slack/Email
```

**Total Estimasi:** 20 menit per hari

---

## 🎓 Apa itu Black Box Testing?

### Definisi
Black Box Testing adalah metode testing dimana tester tidak perlu tahu internal code atau struktur sistem. Tester hanya fokus pada:
- **Input**: Data yang dimasukkan ke sistem
- **Output**: Hasil yang diharapkan dari sistem
- **Behavior**: Bagaimana sistem bereaksi terhadap input

### Karakteristik
- ✅ Tidak perlu akses ke source code
- ✅ Fokus pada fungsionalitas
- ✅ Dari perspektif user
- ✅ Test berdasarkan requirement

### Keuntungan
- Tester tidak perlu background programming
- Menemukan bug dari perspektif user
- Efektif untuk functional testing
- Bisa dilakukan parallel dengan development

---

## 📝 Cara Menggunakan Dokumen Testing

### Step 1: Persiapan

1. **Print atau Buka di Layar Kedua**
   - Print dokumen BLACK_BOX_TESTING.md
   - Atau buka di monitor/tablet kedua

2. **Setup Environment**
   ```bash
   # Backend
   cd ppdb
   uvicorn main:app --reload
   
   # Frontend (terminal baru)
   cd frontend
   npm run dev
   ```

3. **Siapkan Test Data**
   - Buat akun admin test
   - Siapkan foto untuk upload
   - Siapkan dokumen untuk pendaftaran

---

### Step 2: Eksekusi Testing

1. **Baca Test Case**
   - Pahami skenario testing
   - Pahami input yang diperlukan
   - Pahami expected output

2. **Jalankan Test**
   - Ikuti langkah-langkah di test case
   - Input data sesuai yang tertera
   - Amati output sistem

3. **Catat Hasil**
   - Centang ☐ Pass jika sesuai expected output
   - Centang ☐ Fail jika tidak sesuai
   - Tulis keterangan di kolom "Keterangan"

4. **Dokumentasi Bug**
   - Screenshot bug
   - Catat langkah reproduksi
   - Catat expected vs actual result

---

### Step 3: Reporting

1. **Hitung Hasil**
   - Hitung total Pass dan Fail per kategori
   - Hitung persentase keberhasilan

2. **Isi Summary Report**
   - Buka BLACK_BOX_TESTING_SUMMARY.md
   - Isi semua section
   - Buat rekomendasi

3. **Submit Laporan**
   - Export ke PDF
   - Kirim ke PM dan development team
   - Attach screenshot bug

---

## 💡 Tips & Best Practices

### Testing Tips

1. **Test di Environment yang Bersih**
   - Gunakan database fresh atau backup
   - Clear browser cache sebelum test
   - Gunakan incognito mode untuk test public pages

2. **Test Secara Sistematis**
   - Ikuti urutan test case
   - Jangan skip test case
   - Catat semua hasil, termasuk yang pass

3. **Reproduksi Bug**
   - Pastikan bug bisa direproduksi
   - Catat langkah-langkah detail
   - Test di browser berbeda jika perlu

4. **Screenshot Everything**
   - Screenshot setiap bug
   - Screenshot hasil yang pass juga (untuk evidence)
   - Gunakan tool seperti Lightshot atau Snipping Tool

5. **Test dari Perspektif User**
   - Bayangkan Anda adalah user biasa
   - Coba input yang tidak biasa
   - Test edge cases

---

### Bug Reporting Best Practices

#### Format Bug Report yang Baik:

```
Bug ID: BUG-001
Title: [Module] - [Deskripsi singkat]
Severity: High / Medium / Low
Priority: High / Medium / Low

Description:
[Deskripsi detail bug]

Steps to Reproduce:
1. [Langkah 1]
2. [Langkah 2]
3. [Langkah 3]

Expected Result:
[Apa yang seharusnya terjadi]

Actual Result:
[Apa yang sebenarnya terjadi]

Environment:
- Browser: Chrome 120
- OS: Windows 11
- Screen: 1920x1080

Screenshot:
[Attach screenshot]

Additional Notes:
[Catatan tambahan jika ada]
```

#### Contoh Bug Report:

```
Bug ID: BUG-001
Title: [Galeri] - Foto tidak muncul setelah upload

Severity: High
Priority: High

Description:
Setelah upload foto di halaman Galeri Sekolah, foto tidak muncul 
di daftar galeri. Namun foto tersimpan di database.

Steps to Reproduce:
1. Login sebagai admin
2. Buka menu "Galeri Sekolah"
3. Klik "Upload Foto"
4. Isi form: Judul "Test", Kategori "Lab"
5. Upload foto test.jpg
6. Klik "Upload"

Expected Result:
- Foto berhasil diupload
- Foto muncul di daftar galeri
- Modal tertutup

Actual Result:
- Foto berhasil diupload (ada di database)
- Foto TIDAK muncul di daftar galeri
- Modal tertutup

Environment:
- Browser: Chrome 120.0.6099.130
- OS: Windows 11
- Screen: 1920x1080

Screenshot:
[screenshot-bug-001.png]

Additional Notes:
Setelah refresh halaman, foto baru muncul. Sepertinya issue 
di state management frontend.
```

---

## 🔍 Severity & Priority Guide

### Severity Levels

**High (Critical)**
- Sistem crash
- Data loss
- Security vulnerability
- Core feature tidak berfungsi
- Contoh: Login tidak bisa, database error

**Medium (Important)**
- Fitur penting tidak berfungsi
- Workaround tersedia
- UI/UX issue yang mengganggu
- Contoh: Filter tidak bekerja, validasi kurang

**Low (Minor)**
- Cosmetic issue
- Typo
- Minor UI issue
- Contoh: Warna tidak sesuai, spacing kurang

### Priority Levels

**High**
- Harus diperbaiki sebelum release
- Blocker untuk testing lanjutan
- Impact ke banyak user

**Medium**
- Harus diperbaiki tapi tidak urgent
- Bisa di-workaround
- Impact ke sebagian user

**Low**
- Nice to have
- Bisa diperbaiki di release berikutnya
- Impact minimal

---

## ❓ FAQ (Frequently Asked Questions)

### Q1: Berapa lama waktu yang dibutuhkan untuk full testing?
**A:** Sekitar 4-6 jam untuk 156 test case. Bisa lebih cepat jika sudah familiar dengan sistem.

### Q2: Apakah harus test semua test case?
**A:** Ya, untuk full testing sebelum release. Untuk daily testing, bisa gunakan QUICK_TESTING_CHECKLIST.md.

### Q3: Bagaimana jika menemukan bug yang tidak ada di test case?
**A:** Catat bug tersebut di section "Additional Bugs Found" dan buat test case baru untuk bug tersebut.

### Q4: Apakah perlu test di semua browser?
**A:** Minimal test di 2 browser (Chrome dan Firefox). Untuk production, test di semua browser yang didukung.

### Q5: Bagaimana cara test responsive?
**A:** Gunakan Chrome DevTools (F12) → Toggle device toolbar (Ctrl+Shift+M) → Pilih device atau custom size.

### Q6: Apa yang harus dilakukan jika banyak test case fail?
**A:** Stop testing, report ke development team, tunggu bug fix, lalu ulangi testing.

### Q7: Apakah perlu test performance?
**A:** Ya, ada section Performance Testing di dokumen. Gunakan Chrome DevTools → Network tab untuk cek load time.

### Q8: Bagaimana cara test security?
**A:** Ikuti test case di section Security Testing. Untuk advanced security testing, gunakan tools seperti OWASP ZAP.

---

## 🛠️ Tools yang Direkomendasikan

### Browser DevTools
- **Chrome DevTools** (F12)
  - Network tab: Cek API response
  - Console tab: Cek error JavaScript
  - Device toolbar: Test responsive

### Screenshot Tools
- **Lightshot** (Windows/Mac)
- **Snipping Tool** (Windows)
- **Snagit** (Premium)

### API Testing
- **Postman** - Test API endpoints
- **Thunder Client** (VS Code extension)

### Performance Testing
- **Google Lighthouse** (Chrome DevTools)
- **GTmetrix** (Online)

### Bug Tracking
- **Jira** (Enterprise)
- **GitHub Issues** (Free)
- **Trello** (Simple)

---

## 📞 Support & Contact

### Jika Ada Pertanyaan:
- **Email**: [email@example.com]
- **Slack**: #ppdb-testing
- **Phone**: [Nomor telepon]

### Dokumentasi Terkait:
- **FITUR_TAG_GALERI.md** - Dokumentasi fitur tag galeri
- **FIX_GALERI_FASILITAS.md** - Dokumentasi fix galeri
- **API_ENDPOINTS.md** - Dokumentasi API
- **ACTIVITY_DIAGRAM_SIMPLE.md** - Activity diagram
- **SEQUENCE_DIAGRAM_SIMPLE.md** - Sequence diagram

---

## 📅 Testing Schedule Template

| Week | Activity | Responsible | Status |
|------|----------|-------------|--------|
| Week 1 | Setup & Preparation | QA Team | ☐ |
| Week 2 | Module 1-5 Testing | QA Team | ☐ |
| Week 3 | Module 6-10 Testing | QA Team | ☐ |
| Week 4 | Module 11-15 Testing | QA Team | ☐ |
| Week 5 | Bug Fixing | Dev Team | ☐ |
| Week 6 | Regression Testing | QA Team | ☐ |
| Week 7 | Final Report & Sign Off | PM | ☐ |

---

## ✅ Checklist Sebelum Mulai Testing

- [ ] Dokumen testing sudah dibaca dan dipahami
- [ ] Environment testing sudah di-setup
- [ ] Database sudah di-backup
- [ ] Test data sudah disiapkan
- [ ] Browser sudah di-update ke versi terbaru
- [ ] Screenshot tool sudah terinstall
- [ ] Bug tracking system sudah siap
- [ ] Kontak development team sudah ada
- [ ] Schedule testing sudah dibuat
- [ ] Stakeholder sudah di-inform

---

**Good luck with your testing! 🚀**

---

**Document Version:** 1.0  
**Last Updated:** 25 Mei 2026  
**Author:** Kiro AI Assistant
