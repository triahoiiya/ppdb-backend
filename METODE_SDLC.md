# METODE SDLC - SISTEM PPDB

## 📚 Metodologi Pengembangan Sistem

Sistem PPDB ini dikembangkan menggunakan **RAD (Rapid Application Development)** sebagai metodologi utama.

---

## 🎯 Pemilihan Metode

### Metode yang Dipilih: **RAD (Rapid Application Development)**

**Alasan Pemilihan**:

1. **Pengembangan Cepat**
   - Sistem dapat diselesaikan dalam waktu singkat (2-3 bulan)
   - Fokus pada prototyping dan iterasi cepat
   - Cocok untuk project dengan deadline ketat

2. **Prototyping Intensif**
   - User dapat melihat dan test prototype sejak awal
   - Feedback langsung dari stakeholder
   - Revisi cepat berdasarkan input user

3. **Reusable Components**
   - Menggunakan framework dan library yang sudah ada (FastAPI, React)
   - Tidak perlu coding from scratch
   - Mempercepat development time

4. **User Involvement Tinggi**
   - User terlibat aktif dalam setiap fase
   - Workshop dan JAD (Joint Application Development) sessions
   - Sistem sesuai kebutuhan nyata

5. **Cocok untuk Sistem PPDB**
   - Requirements relatif jelas dan stabil
   - Scope terbatas dan well-defined
   - Perlu deployment cepat sebelum periode PPDB

---

## 📊 Perbandingan dengan Metode Lain

| Aspek | Waterfall | Agile | Prototyping | **RAD** |
|-------|-----------|-------|-------------|---------|
| **Kecepatan Development** | ❌ Lambat | ⚠️ Sedang | ⚠️ Sedang | ✅ **Sangat Cepat** |
| **Time to Market** | ❌ Lama | ⚠️ Sedang | ⚠️ Sedang | ✅ **Cepat (60-90 hari)** |
| **Prototyping** | ❌ Tidak ada | ⚠️ Minimal | ✅ Ya | ✅ **Intensif** |
| **User Involvement** | ❌ Minimal | ✅ Tinggi | ✅ Tinggi | ✅ **Sangat Tinggi** |
| **Reusability** | ⚠️ Rendah | ⚠️ Sedang | ⚠️ Rendah | ✅ **Tinggi** |
| **Cocok untuk deadline ketat** | ❌ Tidak | ⚠️ Cukup | ⚠️ Cukup | ✅ **Sangat Cocok** |
| **Dokumentasi** | ✅ Lengkap | ⚠️ Minimal | ⚠️ Minimal | ⚠️ **Fokus pada prototype** |
| **Cocok untuk PPDB** | ❌ Tidak | ✅ Ya | ✅ Ya | ✅ **Sangat Cocok** |

**Kesimpulan**: RAD adalah pilihan terbaik untuk sistem PPDB karena:
- ✅ Pengembangan sangat cepat (2-3 bulan)
- ✅ Prototyping intensif dengan user involvement tinggi
- ✅ Memanfaatkan reusable components (FastAPI, React, MySQL)
- ✅ Cocok untuk project dengan deadline ketat (sebelum periode PPDB)
- ✅ Requirements PPDB relatif jelas dan stabil

---

## 🔄 Fase-Fase RAD

RAD terdiri dari **4 fase utama** yang berjalan secara iteratif dan cepat:

```
┌─────────────────────────────────────────────────────────────┐
│                    RAD LIFECYCLE                            │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  FASE 1: REQUIREMENTS PLANNING (1 Minggu)                  │
│  ┌──────────────────────────────────────────┐              │
│  │ • Workshop dengan stakeholders           │              │
│  │ • JAD (Joint Application Development)    │              │
│  │ • Identifikasi requirements              │              │
│  │ • Prioritas fitur (Must/Should/Could)    │              │
│  │ • Define scope & timeline                │              │
│  └──────────────────────────────────────────┘              │
│                      ↓                                      │
│  FASE 2: USER DESIGN (2-3 Minggu)                          │
│  ┌──────────────────────────────────────────┐              │
│  │ • Prototyping (UI/UX mockup)             │              │
│  │ • Database design (ERD)                  │              │
│  │ • System architecture                    │              │
│  │ • User review & feedback                 │              │
│  │ • Iterasi prototype sampai approved      │              │
│  └──────────────────────────────────────────┘              │
│                      ↓                                      │
│  FASE 3: CONSTRUCTION (6-8 Minggu)                         │
│  ┌──────────────────────────────────────────┐              │
│  │ • Rapid development dengan tools         │              │
│  │ • Reuse components (FastAPI, React)      │              │
│  │ • Continuous testing                     │              │
│  │ • Daily user feedback                    │              │
│  │ • Iterasi cepat (build-test-refine)      │              │
│  └──────────────────────────────────────────┘              │
│                      ↓                                      │
│  FASE 4: CUTOVER (1-2 Minggu)                              │
│  ┌──────────────────────────────────────────┐              │
│  │ • User acceptance testing (UAT)          │              │
│  │ • Data migration                         │              │
│  │ • User training                          │              │
│  │ • Deployment ke production               │              │
│  │ • Go-live & monitoring                   │              │
│  └──────────────────────────────────────────┘              │
│                                                             │
└─────────────────────────────────────────────────────────────┘

Total Durasi: 10-14 Minggu (2.5-3.5 Bulan)
```

### Karakteristik Kunci RAD:

1. **Timeboxing**: Setiap fase punya deadline ketat
2. **Prototyping**: Build-test-refine cycle yang cepat
3. **Reusability**: Maksimalkan penggunaan framework/library
4. **User Workshops**: Stakeholder terlibat aktif di setiap fase
5. **Parallel Development**: Tim bisa kerja parallel di modul berbeda

---

## 📅 Timeline Pengembangan RAD

### FASE 1: REQUIREMENTS PLANNING (1 Minggu)

**Tujuan**: Mendefinisikan requirements dan scope project secara cepat

**Aktivitas**:

1. **Kickoff Meeting** (Hari 1)
   - Perkenalan tim
   - Penjelasan metode RAD
   - Set expectations

2. **JAD Workshop** (Hari 2-3)
   - Joint Application Development session
   - Stakeholder: Kepala Sekolah, Admin, Guru, Calon Siswa (sample)
   - Brainstorming requirements
   - Prioritas fitur (MoSCoW method)

3. **Requirements Documentation** (Hari 4-5)
   - Dokumentasi hasil workshop
   - Buat requirements list
   - Define acceptance criteria
   - Approval dari stakeholder

**Deliverables**:
- ✅ Requirements Document
- ✅ Feature Priority List (Must/Should/Could/Won't)
- ✅ Project Timeline
- ✅ Resource Plan

**Tools**:
- Google Meet/Zoom untuk workshop
- Miro/Mural untuk brainstorming
- Google Docs untuk dokumentasi

---

### FASE 2: USER DESIGN (2-3 Minggu)

**Tujuan**: Membuat prototype yang dapat di-review dan di-approve user

**Aktivitas**:

#### **Week 1: Initial Prototype**

**Hari 1-2: UI/UX Design**
- Wireframe low-fidelity (sketsa)
- Mockup high-fidelity (Figma)
- Design system (colors, typography, components)

**Hari 3-4: Database Design**
- Entity Relationship Diagram (ERD)
- Table structure
- Relationships & constraints
- Sample data

**Hari 5: System Architecture**
- Architecture diagram
- Technology stack
- API design
- Security design

#### **Week 2: Prototype Development**

**Hari 1-3: Build Prototype**
- Frontend prototype (React)
- Backend API skeleton (FastAPI)
- Database setup (MySQL)
- Integration

**Hari 4-5: User Review Session**
- Demo prototype ke stakeholder
- Collect feedback
- Prioritize changes

#### **Week 3: Prototype Refinement**

**Hari 1-3: Revisi Prototype**
- Implement feedback
- UI/UX improvements
- Additional features

**Hari 4-5: Final Review & Approval**
- Demo revised prototype
- Get sign-off dari stakeholder
- Freeze design

**Deliverables**:
- ✅ UI/UX Mockup (Approved)
- ✅ Database ERD (Approved)
- ✅ System Architecture Diagram
- ✅ Working Prototype (Frontend + Backend skeleton)
- ✅ API Documentation (Swagger)

**Tools**:
- Figma untuk UI/UX design
- Draw.io untuk ERD & architecture
- React + FastAPI untuk prototype
- MySQL Workbench untuk database

---

### FASE 3: CONSTRUCTION (6-8 Minggu)

**Tujuan**: Rapid development dengan continuous user feedback

**Pendekatan**: Parallel development dengan timeboxing ketat

#### **Module 1: Registration System (2 minggu)**

**Week 1: Core Registration**
- [ ] Database tables (siswa, pendaftaran, alamat, keluarga, prestasi)
- [ ] API: POST /api/siswa/daftar
- [ ] Form pendaftaran (multi-step)
- [ ] Validasi NIK (16 digit, unique)
- [ ] Auto-generate nomor pendaftaran
- [ ] Unit testing

**Week 2: Geocoding & Distance**
- [ ] Geocoding service (Nominatim API)
- [ ] Distance calculation (Haversine formula)
- [ ] Integration dengan form pendaftaran
- [ ] Testing dengan real addresses
- [ ] User review & feedback

**Acceptance Criteria**:
- ✅ Form dapat diisi lengkap (data pribadi, keluarga, prestasi)
- ✅ NIK duplikat ditolak dengan error message
- ✅ Jarak ke sekolah otomatis terhitung
- ✅ Nomor pendaftaran ter-generate (format: PPDB-YYYY-XXXX)
- ✅ Data tersimpan ke database dengan benar

---

#### **Module 2: Admin Dashboard (2 minggu)**

**Week 1: Authentication & Dashboard**
- [ ] JWT authentication system
- [ ] Admin login page
- [ ] Dashboard layout (sidebar, header)
- [ ] API: GET /api/siswa/ (list pendaftar)
- [ ] Table dengan pagination & filter
- [ ] Unit testing

**Week 2: Verification System**
- [ ] API: GET /api/siswa/{id} (detail pendaftar)
- [ ] API: PUT /api/siswa/{id}/status (update status)
- [ ] Detail pendaftar page
- [ ] Tombol terima/tolak/pending
- [ ] Status history tracking
- [ ] User review & feedback

**Acceptance Criteria**:
- ✅ Admin dapat login dengan username/password
- ✅ Dashboard menampilkan semua pendaftar
- ✅ Filter status (semua/pending/diterima/ditolak) berfungsi
- ✅ Admin dapat lihat detail lengkap pendaftar
- ✅ Admin dapat update status pendaftar
- ✅ Perubahan status tersimpan dan ter-track

---

#### **Module 3: Public Result Check (1.5 minggu)**

**Week 1: Result Check System**
- [ ] API: POST /api/siswa/cek-hasil
- [ ] Form cek hasil (2 kolom: form left, result right)
- [ ] Captcha generator (math questions)
- [ ] Rate limiting (3 fails = 30s block)
- [ ] Display hasil (diterima/ditolak/pending)
- [ ] Unit testing

**Week 2 (3 hari): Document Display**
- [ ] API: GET /api/jadwal/ (get jadwal & dokumen)
- [ ] Display dokumen daftar ulang (checklist)
- [ ] Display jarak ke sekolah
- [ ] Responsive design
- [ ] User review & feedback

**Acceptance Criteria**:
- ✅ Siswa dapat cek hasil dengan NIK + tanggal lahir
- ✅ Captcha berfungsi (math questions)
- ✅ Rate limiting aktif (prevent brute force)
- ✅ Hasil ditampilkan dengan jelas
- ✅ Dokumen daftar ulang muncul jika diterima
- ✅ Jarak ke sekolah ditampilkan

---

#### **Module 4: Content Management (1.5 minggu)**

**Week 1: Jadwal & Konten**
- [ ] API: CRUD jadwal PPDB
- [ ] Frontend: Kelola Jadwal
- [ ] API: CRUD konten (pengumuman, profil, visi misi)
- [ ] Frontend: Kelola Konten
- [ ] Image upload functionality
- [ ] Unit testing

**Week 2 (3 hari): Guru, Ekskul, Galeri**
- [ ] API: CRUD guru, ekstrakurikuler, galeri
- [ ] Frontend: Kelola Guru/Ekskul/Galeri
- [ ] Image upload & preview
- [ ] User review & feedback

**Acceptance Criteria**:
- ✅ Admin dapat set jadwal PPDB (pendaftaran, pengumuman, daftar ulang)
- ✅ Admin dapat input dokumen yang perlu dibawa
- ✅ Admin dapat kelola semua konten website
- ✅ Admin dapat upload foto guru/ekskul/galeri
- ✅ Konten tampil di halaman publik

---

#### **Module 5: Reporting & Export (1 minggu)**

**Week 1: Export & Reports**
- [ ] API: GET /api/rekap/export (Excel export)
- [ ] Frontend: Rekap Data page
- [ ] Filter by status, tanggal, tahun ajaran
- [ ] Export to Excel (openpyxl)
- [ ] Statistics dashboard
- [ ] User review & feedback

**Acceptance Criteria**:
- ✅ Admin dapat export data ke Excel
- ✅ Filter berfungsi dengan baik
- ✅ Excel file berisi semua data lengkap
- ✅ Statistics ditampilkan (total, diterima, ditolak, pending)

---

### FASE 4: CUTOVER (1-2 Minggu)

**Tujuan**: Finalisasi, testing, training, dan deployment

**Aktivitas**:

#### **Week 1: Testing & Refinement**

**Hari 1-2: User Acceptance Testing (UAT)**
- Stakeholder test semua fitur
- Test dengan real data
- Collect feedback & issues
- Prioritize fixes

**Hari 3-4: Bug Fixing & Polish**
- Fix critical bugs
- UI/UX improvements
- Performance optimization
- Code refactoring

**Hari 5: Final Review**
- Demo final system
- Get approval dari stakeholder
- Sign-off UAT

#### **Week 2: Deployment & Training**

**Hari 1-2: Deployment Preparation**
- Setup production server (VPS)
- Database migration
- SSL certificate setup
- Domain configuration
- Environment variables

**Hari 3: Deployment**
- Deploy backend (FastAPI)
- Deploy frontend (React)
- Database setup
- Testing di production
- Monitoring setup (Sentry)

**Hari 4: User Training**
- Training untuk admin
- Training untuk operator
- User manual distribution
- Q&A session

**Hari 5: Go-Live**
- Soft launch (internal testing)
- Hard launch (public announcement)
- Monitoring & support
- Hotfix jika ada issues

**Deliverables**:
- ✅ UAT Report
- ✅ Bug Fix Report
- ✅ Deployed System (Production)
- ✅ User Manual (Admin & Calon Siswa)
- ✅ Training Materials
- ✅ Go-Live Checklist

---

### MAINTENANCE & SUPPORT (Ongoing)

**Aktivitas**:
- Bug fixes (critical: 24 jam, major: 3 hari, minor: 1 minggu)
- Feature enhancements (evaluate & prioritize)
- Performance monitoring (uptime, response time)
- Security updates (monthly)
- User support (email/WhatsApp)
- Backup & recovery (daily backup)

**SLA (Service Level Agreement)**:
- Uptime: > 99%
- Response time: < 2 seconds
- Critical bug fix: < 24 jam
- Support response: < 4 jam (working hours)

---

## 👥 Roles & Responsibilities

### Product Owner
- Define product vision
- Prioritize backlog
- Accept/reject features
- Stakeholder communication

### Scrum Master (Optional untuk tim kecil)
- Facilitate ceremonies
- Remove blockers
- Ensure Agile practices

### Development Team
- **Backend Developer**: API, database, business logic
- **Frontend Developer**: UI/UX, user interaction
- **Full-stack Developer**: Both backend & frontend
- **Tester**: Quality assurance, testing

---

## 📈 Metrics & KPI

### Sprint Metrics
- **Velocity**: Story points completed per sprint
- **Burndown Chart**: Progress tracking
- **Sprint Goal Achievement**: % of committed stories completed

### Quality Metrics
- **Code Coverage**: Target 80%
- **Bug Density**: Bugs per 1000 lines of code
- **Defect Removal Efficiency**: % bugs found before production

### Performance Metrics
- **Response Time**: < 2 seconds
- **Uptime**: > 99%
- **Concurrent Users**: Support 100+ users

---

## 🛠️ Tools & Technologies

### Development
- **Backend**: Python (FastAPI)
- **Frontend**: React.js
- **Database**: MySQL
- **Version Control**: Git + GitHub

### Project Management
- **Backlog**: Trello / Jira
- **Communication**: Slack / WhatsApp
- **Documentation**: Markdown / Confluence

### Testing
- **Unit Test**: pytest (Python), Jest (React)
- **API Test**: Postman
- **E2E Test**: Selenium / Cypress

### Deployment
- **Server**: VPS (DigitalOcean / AWS)
- **Web Server**: Nginx
- **Process Manager**: PM2 / Supervisor
- **Monitoring**: Sentry / New Relic

---

## 📚 Dokumentasi

### Technical Documentation
1. **System Architecture Document**
2. **Database Design (ERD)**
3. **API Documentation (Swagger/OpenAPI)**
4. **Code Documentation (Docstrings)**

### User Documentation
1. **User Manual** (untuk calon siswa)
2. **Admin Manual** (untuk admin sekolah)
3. **FAQ**
4. **Video Tutorial**

### Project Documentation
1. **Product Backlog**
2. **Sprint Reports**
3. **Meeting Minutes**
4. **Change Log**

---

## ✅ Keuntungan Metode Agile untuk PPDB

### 1. Adaptif terhadap Perubahan
**Contoh Real**:
- User minta: "Ubah warna dari dark ke light" → Langsung dikerjakan di sprint berikutnya
- User minta: "Tambah jarak ke sekolah" → Langsung ditambahkan
- User minta: "Hapus banner besar" → Langsung dihapus

### 2. Feedback Cepat
- Setiap 2 minggu ada demo
- User langsung test dan kasih feedback
- Tidak perlu tunggu sampai akhir project

### 3. Risiko Rendah
- Jika ada masalah, terdeteksi cepat
- Mudah rollback ke sprint sebelumnya
- Testing continuous, bukan di akhir

### 4. Transparansi Tinggi
- Stakeholder tahu progress real-time
- Burndown chart menunjukkan kemajuan
- Demo setiap sprint

### 5. Quality Tinggi
- Testing di setiap sprint
- Code review continuous
- Refactoring regular

---

## 🎓 Untuk Skripsi/Tugas Akhir

### Bab Metodologi Penelitian

**3.1 Metode Pengembangan Sistem**

Penelitian ini menggunakan metode **Agile Software Development** dengan pendekatan **Iterative dan Incremental**. Metode ini dipilih karena:

1. Kebutuhan sistem PPDB yang dinamis dan dapat berubah sesuai kebijakan sekolah
2. Perlunya feedback cepat dari stakeholder (kepala sekolah, admin, calon siswa)
3. Pengembangan bertahap mengurangi risiko kegagalan sistem
4. Fleksibilitas tinggi dalam mengakomodasi perubahan requirements

**3.2 Tahapan Pengembangan**

Pengembangan sistem dilakukan dalam 5 fase utama:
1. Inisiasi & Perencanaan (1 minggu)
2. Prototyping (1 minggu)
3. Iterative Development - 5 Sprint (10 minggu)
4. Testing & Deployment (2 minggu)
5. Maintenance & Support (ongoing)

Total durasi pengembangan: **14 minggu** (3.5 bulan)

**3.3 Sprint Planning**

Setiap sprint berdurasi 2 minggu dengan aktivitas:
- Sprint Planning (awal sprint)
- Daily Standup (setiap hari)
- Development & Testing (continuous)
- Sprint Review (akhir sprint)
- Sprint Retrospective (akhir sprint)

---

## 📊 Kesimpulan

Metode **Agile Development** terbukti efektif untuk pengembangan Sistem PPDB karena:

✅ **Fleksibel** - Mudah adaptasi perubahan  
✅ **Cepat** - Rilis fitur bertahap  
✅ **Berkualitas** - Testing continuous  
✅ **User-centric** - Feedback langsung dari user  
✅ **Risiko rendah** - Masalah terdeteksi cepat  

Dibandingkan dengan Waterfall yang kaku dan linear, Agile memberikan value lebih cepat dan sesuai kebutuhan nyata stakeholder.

---

**Referensi**:
- Pressman, R. S. (2014). Software Engineering: A Practitioner's Approach
- Sommerville, I. (2015). Software Engineering
- Schwaber, K. & Sutherland, J. (2020). The Scrum Guide
- Beck, K. et al. (2001). Manifesto for Agile Software Development

---

**Dibuat untuk**: Sistem PPDB SD  
**Metode**: Agile (Iterative & Incremental)  
**Status**: ✅ Implemented & Proven Effective
