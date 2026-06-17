"""
Service layer untuk PPDB dengan struktur database v2
Menggunakan tabel: siswa, pendaftaran, keluarga, alamat, prestasi
"""

from sqlalchemy.orm import Session
from sqlalchemy import text, and_, or_
from fastapi import HTTPException
from app.db.models.siswa_model import Siswa
from app.db.models.pendaftaran_model import Pendaftaran
from app.db.models.keluarga_model import Keluarga
from app.db.models.jadwal_model import JadwalPPDB
from . import schema
from typing import List, Optional, Tuple
from datetime import datetime, date

def get_siswa_by_nik(db: Session, nik: str) -> Optional[Siswa]:
    """Get siswa by NIK"""
    return db.query(Siswa).filter(Siswa.nik == nik).first()

def generate_nomor_pendaftaran(tahun_ajaran: str, id_siswa: int) -> str:
    """Generate nomor pendaftaran unik"""
    tahun_clean = tahun_ajaran.replace('/', '')
    return f"PPDB{tahun_clean}{id_siswa:04d}"

def check_jadwal_ppdb(db: Session, tahun_ajaran: str) -> dict:
    """
    Check jadwal PPDB untuk tahun ajaran tertentu
    Menggunakan db_admin untuk query jadwal
    """
    from app.db.session_admin import SessionLocalAdmin
    db_admin = SessionLocalAdmin()
    try:
        jadwal = db_admin.query(JadwalPPDB).filter(
            JadwalPPDB.tahun_ajaran == tahun_ajaran
        ).first()

        if not jadwal:
            return {
                'is_open': False,
                'status': 'tidak_ada_jadwal',
                'message': 'Jadwal pendaftaran belum tersedia',
                'tahun_ajaran': tahun_ajaran
            }

        status_info = jadwal.get_status_info()
        status_info['tahun_ajaran'] = tahun_ajaran
        return status_info
    finally:
        db_admin.close()


def get_jadwal_aktif(db: Session) -> Optional[JadwalPPDB]:
    """Get jadwal PPDB yang sedang aktif dari db_admin"""
    from app.db.session_admin import SessionLocalAdmin
    db_admin = SessionLocalAdmin()
    try:
        return db_admin.query(JadwalPPDB).filter(
            JadwalPPDB.status == 'active'
        ).first()
    finally:
        db_admin.close()

def create_pendaftaran(db: Session, data: schema.PendaftaranInput) -> dict:
    """
    Create pendaftaran baru dengan struktur database v2.
    Insert ke tabel: siswa, pendaftaran, alamat, keluarga, prestasi
    """
    
    # 1. Check apakah NIK sudah terdaftar
    existing_siswa = db.query(Siswa).filter(Siswa.nik == data.siswa.nik).first()
    if existing_siswa:
        # Cek apakah sudah pernah daftar di tahun ajaran yang sama
        existing_pendaftaran = db.query(Pendaftaran).filter(
            Pendaftaran.id_siswa == existing_siswa.id,
            Pendaftaran.tahun_ajaran == data.tahun_ajaran
        ).first()
        
        if existing_pendaftaran:
            raise HTTPException(
                status_code=400, 
                detail=f"NIK {data.siswa.nik} sudah terdaftar untuk tahun ajaran {data.tahun_ajaran} dengan nomor pendaftaran {existing_pendaftaran.nomor_pendaftaran}"
            )
        else:
            raise HTTPException(
                status_code=400,
                detail=f"NIK {data.siswa.nik} sudah terdaftar atas nama {existing_siswa.nama_lengkap}. Satu NIK hanya dapat digunakan untuk satu pendaftaran."
            )
    
    # 2. Check jadwal PPDB
    jadwal_info = check_jadwal_ppdb(db, data.tahun_ajaran)
    
    if not jadwal_info['is_open']:
        return {
            'success': False,
            'error': 'pendaftaran_tutup',
            'message': jadwal_info['message'],
            'status_info': jadwal_info
        }
    
    # Convert tanggal_lahir string ke date object
    tanggal_lahir = data.siswa.tanggal_lahir
    if isinstance(tanggal_lahir, str):
        tanggal_lahir = date.fromisoformat(tanggal_lahir)
    
    # 3. Create siswa (data master - biodata only)
    db_siswa = Siswa(
        nik=data.siswa.nik,
        nama_lengkap=data.siswa.nama_lengkap,
        jenis_kelamin=data.siswa.jenis_kelamin,
        agama=data.siswa.agama,
        tempat_lahir=data.siswa.tempat_lahir,
        tanggal_lahir=tanggal_lahir,
    )
    
    db.add(db_siswa)
    db.flush()  # Get id_siswa without committing
    
    # 4. Create pendaftaran (proses PPDB)
    nomor_pendaftaran = generate_nomor_pendaftaran(data.tahun_ajaran, db_siswa.id)
    
    db_pendaftaran = Pendaftaran(
        id_siswa=db_siswa.id,
        tahun_ajaran=data.tahun_ajaran,
        nomor_pendaftaran=nomor_pendaftaran,
        status='pending'
    )
    
    db.add(db_pendaftaran)
    db.flush()
    
    # 5. Insert alamat + hitung jarak ke sekolah (jika tidak diisi manual)
    jarak_km_final = data.alamat.jarak_km
    latitude_final = None
    longitude_final = None
    
    # Jika jarak_km tidak diisi, coba hitung otomatis dengan geocoding
    if jarak_km_final is None:
        from app.utils.geocoder import get_jarak_ke_sekolah
        geo = get_jarak_ke_sekolah(
            desa=data.alamat.desa,
            kecamatan=data.alamat.kecamatan,
            kabupaten=data.alamat.kabupaten,
            provinsi=data.alamat.provinsi,
            alamat=data.alamat.alamat,
        )
        jarak_km_final = geo['jarak_km']
        latitude_final = geo['latitude']
        longitude_final = geo['longitude']
    
    db.execute(text("""
        INSERT INTO alamat (id_siswa, alamat, rt, rw, desa, kecamatan, kabupaten, provinsi, kode_pos, latitude, longitude, jarak_km)
        VALUES (:id_siswa, :alamat, :rt, :rw, :desa, :kecamatan, :kabupaten, :provinsi, :kode_pos, :latitude, :longitude, :jarak_km)
    """), {
        'id_siswa': db_siswa.id,
        'alamat': data.alamat.alamat,
        'rt': data.alamat.rt,
        'rw': data.alamat.rw,
        'desa': data.alamat.desa,
        'kecamatan': data.alamat.kecamatan,
        'kabupaten': data.alamat.kabupaten,
        'provinsi': data.alamat.provinsi,
        'kode_pos': data.alamat.kode_pos,
        'latitude': latitude_final,
        'longitude': longitude_final,
        'jarak_km': jarak_km_final,
    })
    
    # 4. Insert keluarga (ayah, ibu, wali)
    for kel in data.keluarga:
        db_keluarga = Keluarga(
            id_siswa=db_siswa.id,
            hubungan=kel.hubungan,
            nama=kel.nama,
            nik=kel.nik,
            tahun_lahir=kel.tahun_lahir,
            pendidikan=kel.pendidikan,
            pekerjaan=kel.pekerjaan,
            penghasilan=kel.penghasilan,
            no_hp=kel.no_hp
        )
        db.add(db_keluarga)
    
    # 5. Insert prestasi (if exists)
    if data.prestasi:
        for p in data.prestasi:
            db.execute(text("""
                INSERT INTO prestasi (id_siswa, nama_prestasi, tingkat, tahun)
                VALUES (:id_siswa, :nama_prestasi, :tingkat, :tahun)
            """), {
                'id_siswa': db_siswa.id,
                'nama_prestasi': p.nama_prestasi,
                'tingkat': p.tingkat,
                'tahun': p.tahun
            })
    
    db.commit()
    db.refresh(db_siswa)
    db.refresh(db_pendaftaran)
    
    return {
        "success": True,
        "message": "Pendaftaran berhasil",
        "id": db_siswa.id,
        "id_pendaftaran": db_pendaftaran.id_pendaftaran,
        "nomor_pendaftaran": nomor_pendaftaran,
        "nik": db_siswa.nik,
        "nama": db_siswa.nama_lengkap,
        "status": db_pendaftaran.status,
        "tahun_ajaran": data.tahun_ajaran
    }

def get_pendaftaran_list(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    search: Optional[str] = None,
    tahun_ajaran: Optional[str] = None
) -> Tuple[List[dict], int]:
    """
    Get list of pendaftaran with JOIN to siswa table
    """
    
    # Build query with JOIN
    query = """
        SELECT 
            s.id,
            s.nik,
            s.nama_lengkap,
            s.jenis_kelamin,
            s.agama,
            s.tempat_lahir,
            s.tanggal_lahir,
            p.id_pendaftaran,
            p.nomor_pendaftaran,
            p.tahun_ajaran,
            p.tanggal_daftar,
            p.status,
            p.catatan,
            p.created_at
        FROM siswa s
        INNER JOIN pendaftaran p ON s.id = p.id_siswa
        WHERE 1=1
    """
    
    params = {}
    
    # Filter by status
    if status:
        query += " AND p.status = :status"
        params['status'] = status
    
    # Filter by tahun_ajaran
    if tahun_ajaran:
        query += " AND p.tahun_ajaran = :tahun_ajaran"
        params['tahun_ajaran'] = tahun_ajaran
    
    # Search by name or NIK
    if search:
        query += " AND (s.nama_lengkap LIKE :search OR s.nik LIKE :search)"
        params['search'] = f"%{search}%"
    
    # Count total
    count_query = f"SELECT COUNT(*) as total FROM ({query}) as subquery"
    total_result = db.execute(text(count_query), params).fetchone()
    total = total_result[0] if total_result else 0
    
    # Add ordering and pagination
    query += " ORDER BY p.tanggal_daftar DESC LIMIT :limit OFFSET :skip"
    params['limit'] = limit
    params['skip'] = skip
    
    # Execute query
    result = db.execute(text(query), params).fetchall()
    
    # Convert to dict
    data = []
    for row in result:
        data.append({
            "id": row[0],
            "nik": row[1],
            "nama_lengkap": row[2],
            "jenis_kelamin": row[3],
            "agama": row[4],
            "tempat_lahir": row[5],
            "tanggal_lahir": str(row[6]) if row[6] else None,
            "id_pendaftaran": row[7],
            "nomor_pendaftaran": row[8],
            "tahun_ajaran": row[9],
            "tanggal_daftar": str(row[10]) if row[10] else None,
            "status": row[11],
            "catatan": row[12],
            "created_at": str(row[13]) if row[13] else None
        })
    
    return data, total

def get_siswa_detail(db: Session, siswa_id: int, tahun_ajaran: Optional[str] = None) -> Optional[dict]:
    """
    Get detail siswa with all related data (pendaftaran, alamat, keluarga, prestasi)
    """
    
    # Get siswa
    siswa = db.query(Siswa).filter(Siswa.id == siswa_id).first()
    if not siswa:
        return None
    
    # Get pendaftaran
    pendaftaran_query = db.query(Pendaftaran).filter(Pendaftaran.id_siswa == siswa_id)
    if tahun_ajaran:
        pendaftaran_query = pendaftaran_query.filter(Pendaftaran.tahun_ajaran == tahun_ajaran)
    pendaftaran = pendaftaran_query.first()
    
    # Get alamat
    alamat_result = db.execute(text("""
        SELECT alamat, rt, rw, desa, kecamatan, kabupaten, provinsi, kode_pos, latitude, longitude, jarak_km
        FROM alamat WHERE id_siswa = :id_siswa
    """), {'id_siswa': siswa_id}).fetchone()
    
    # Get keluarga
    keluarga_result = db.execute(text("""
        SELECT hubungan, nama, nik, tahun_lahir, pendidikan, pekerjaan, penghasilan, no_hp
        FROM keluarga WHERE id_siswa = :id_siswa
    """), {'id_siswa': siswa_id}).fetchall()
    
    # Get prestasi
    prestasi_result = db.execute(text("""
        SELECT nama_prestasi, tingkat, tahun
        FROM prestasi WHERE id_siswa = :id_siswa
    """), {'id_siswa': siswa_id}).fetchall()
    
    # Build response
    result = {
        "id": siswa.id,
        "nik": siswa.nik,
        "nama_lengkap": siswa.nama_lengkap,
        "jenis_kelamin": siswa.jenis_kelamin,
        "agama": siswa.agama,
        "tempat_lahir": siswa.tempat_lahir,
        "tanggal_lahir": str(siswa.tanggal_lahir) if siswa.tanggal_lahir else None,
        "created_at": str(siswa.created_at) if siswa.created_at else None,
        "pendaftaran": None,
        "alamat": None,
        "keluarga": [],
        "prestasi": []
    }
    
    # Add pendaftaran
    if pendaftaran:
        result["pendaftaran"] = {
            "id_pendaftaran": pendaftaran.id_pendaftaran,
            "nomor_pendaftaran": pendaftaran.nomor_pendaftaran,
            "tahun_ajaran": pendaftaran.tahun_ajaran,
            "tanggal_daftar": str(pendaftaran.tanggal_daftar) if pendaftaran.tanggal_daftar else None,
            "status": pendaftaran.status,
            "catatan": pendaftaran.catatan
        }
    
    # Add alamat
    if alamat_result:
        result["alamat"] = {
            "alamat": alamat_result[0],
            "rt": alamat_result[1],
            "rw": alamat_result[2],
            "desa": alamat_result[3],
            "kecamatan": alamat_result[4],
            "kabupaten": alamat_result[5],
            "provinsi": alamat_result[6],
            "kode_pos": alamat_result[7],
            "latitude": float(alamat_result[8]) if alamat_result[8] else None,
            "longitude": float(alamat_result[9]) if alamat_result[9] else None,
            "jarak_km": float(alamat_result[10]) if alamat_result[10] else None,
        }
    
    # Add keluarga
    for kel in keluarga_result:
        result["keluarga"].append({
            "hubungan": kel[0],
            "nama": kel[1],
            "nik": kel[2],
            "tahun_lahir": kel[3],
            "pendidikan": kel[4],
            "pekerjaan": kel[5],
            "penghasilan": float(kel[6]) if kel[6] else None,
            "no_hp": kel[7]
        })
    
    # Add prestasi
    for pres in prestasi_result:
        result["prestasi"].append({
            "nama_prestasi": pres[0],
            "tingkat": pres[1],
            "tahun": pres[2]
        })
    
    return result

def update_status_pendaftaran(
    db: Session,
    siswa_id: int,
    status: str,
    catatan: Optional[str] = None,
    tahun_ajaran: Optional[str] = None
) -> Optional[dict]:
    """
    Update status pendaftaran (verified/rejected)
    """
    
    # Find pendaftaran
    query = db.query(Pendaftaran).filter(Pendaftaran.id_siswa == siswa_id)
    if tahun_ajaran:
        query = query.filter(Pendaftaran.tahun_ajaran == tahun_ajaran)
    
    pendaftaran = query.first()
    if not pendaftaran:
        return None
    
    # Update status
    pendaftaran.status = status
    pendaftaran.catatan = catatan
    
    if status == 'verified':
        pendaftaran.verified_at = datetime.utcnow()
    
    db.commit()
    db.refresh(pendaftaran)
    
    return {
        "id_pendaftaran": pendaftaran.id_pendaftaran,
        "id_siswa": pendaftaran.id_siswa,
        "status": pendaftaran.status,
        "catatan": pendaftaran.catatan,
        "verified_at": str(pendaftaran.verified_at) if pendaftaran.verified_at else None
    }

def get_statistics(db: Session, tahun_ajaran: Optional[str] = None) -> dict:
    """
    Get statistics from pendaftaran table
    """
    
    query = "SELECT status, COUNT(*) as count FROM pendaftaran"
    params = {}
    
    if tahun_ajaran:
        query += " WHERE tahun_ajaran = :tahun_ajaran"
        params['tahun_ajaran'] = tahun_ajaran
    
    query += " GROUP BY status"
    
    result = db.execute(text(query), params).fetchall()
    
    stats = {
        "total": 0,
        "verified": 0,
        "pending": 0,
        "rejected": 0
    }
    
    for row in result:
        status = row[0]
        count = row[1]
        stats[status] = count
        stats["total"] += count
    
    return stats

def calculate_age_on_july_1st(tanggal_lahir: date, tahun_ajaran: str) -> float:
    """
    Hitung usia siswa pada tanggal 1 Juli tahun ajaran
    
    Args:
        tanggal_lahir: Tanggal lahir siswa
        tahun_ajaran: Format "2024/2025"
    
    Returns:
        Usia dalam tahun (float)
    """
    # Ambil tahun pertama dari tahun ajaran (contoh: 2024 dari "2024/2025")
    tahun_mulai = int(tahun_ajaran.split('/')[0])
    
    # Tanggal referensi: 1 Juli tahun ajaran
    tanggal_referensi = date(tahun_mulai, 7, 1)
    
    # Hitung selisih hari
    selisih_hari = (tanggal_referensi - tanggal_lahir).days
    
    # Konversi ke tahun (365.25 untuk memperhitungkan tahun kabisat)
    usia = selisih_hari / 365.25
    
    return usia

def proses_seleksi_otomatis(
    db: Session,
    tahun_ajaran: str,
    kuota: int = 60
) -> dict:
    """
    Proses seleksi otomatis berdasarkan kriteria:
    1. Minimal usia 6 tahun pada 1 Juli
    2. Prioritas usia 7 tahun
    3. Kuota maksimal 60 siswa
    
    Args:
        db: Database session
        tahun_ajaran: Tahun ajaran yang akan diseleksi
        kuota: Jumlah maksimal siswa yang diterima (default: 60)
    
    Returns:
        Dictionary dengan hasil seleksi
    """
    
    # Ambil semua pendaftaran dengan status pending untuk tahun ajaran tertentu
    query = """
        SELECT 
            s.id,
            s.nama_lengkap,
            s.tanggal_lahir,
            p.id_pendaftaran,
            p.nomor_pendaftaran
        FROM siswa s
        INNER JOIN pendaftaran p ON s.id = p.id_siswa
        WHERE p.tahun_ajaran = :tahun_ajaran
        AND p.status = 'pending'
        ORDER BY s.tanggal_lahir ASC
    """
    
    result = db.execute(text(query), {'tahun_ajaran': tahun_ajaran}).fetchall()
    
    # Hitung usia dan kategorikan
    calon_siswa = []
    ditolak_usia = []
    
    for row in result:
        siswa_id = row[0]
        nama = row[1]
        tanggal_lahir = row[2]
        id_pendaftaran = row[3]
        nomor_pendaftaran = row[4]
        
        # Hitung usia pada 1 Juli
        usia = calculate_age_on_july_1st(tanggal_lahir, tahun_ajaran)
        
        if usia < 6.0:
            # Tolak jika usia kurang dari 6 tahun
            ditolak_usia.append({
                'id_siswa': siswa_id,
                'id_pendaftaran': id_pendaftaran,
                'nama': nama,
                'usia': round(usia, 2),
                'alasan': f'Usia kurang dari 6 tahun (usia: {round(usia, 2)} tahun)'
            })
        else:
            # Masukkan ke calon siswa
            calon_siswa.append({
                'id_siswa': siswa_id,
                'id_pendaftaran': id_pendaftaran,
                'nama': nama,
                'tanggal_lahir': tanggal_lahir,
                'usia': usia,
                'nomor_pendaftaran': nomor_pendaftaran
            })
    
    # Urutkan calon siswa berdasarkan prioritas:
    # 1. Usia lebih tua (lebih dekat ke 7 tahun atau lebih)
    # 2. Tanggal lahir lebih awal (lebih tua)
    calon_siswa.sort(key=lambda x: (-x['usia'], x['tanggal_lahir']))
    
    # Ambil sesuai kuota
    diterima = calon_siswa[:kuota]
    ditolak_kuota = calon_siswa[kuota:]
    
    # Update status di database
    hasil = {
        'diterima': [],
        'ditolak_usia': [],
        'ditolak_kuota': [],
        'total_diterima': 0,
        'total_ditolak': 0
    }
    
    # Proses yang diterima
    for siswa in diterima:
        db.execute(text("""
            UPDATE pendaftaran 
            SET status = 'verified',
                catatan = :catatan,
                verified_at = :verified_at
            WHERE id_pendaftaran = :id_pendaftaran
        """), {
            'id_pendaftaran': siswa['id_pendaftaran'],
            'catatan': f"Diterima - Usia: {round(siswa['usia'], 2)} tahun pada 1 Juli",
            'verified_at': datetime.utcnow()
        })
        
        hasil['diterima'].append({
            'nomor_pendaftaran': siswa['nomor_pendaftaran'],
            'nama': siswa['nama'],
            'usia': round(siswa['usia'], 2)
        })
    
    # Proses yang ditolak karena usia
    for siswa in ditolak_usia:
        db.execute(text("""
            UPDATE pendaftaran 
            SET status = 'rejected',
                catatan = :catatan
            WHERE id_pendaftaran = :id_pendaftaran
        """), {
            'id_pendaftaran': siswa['id_pendaftaran'],
            'catatan': siswa['alasan']
        })
        
        hasil['ditolak_usia'].append({
            'nama': siswa['nama'],
            'usia': siswa['usia'],
            'alasan': siswa['alasan']
        })
    
    # Proses yang ditolak karena kuota
    for siswa in ditolak_kuota:
        db.execute(text("""
            UPDATE pendaftaran 
            SET status = 'rejected',
                catatan = :catatan
            WHERE id_pendaftaran = :id_pendaftaran
        """), {
            'id_pendaftaran': siswa['id_pendaftaran'],
            'catatan': f"Ditolak - Kuota penuh (usia: {round(siswa['usia'], 2)} tahun)"
        })
        
        hasil['ditolak_kuota'].append({
            'nomor_pendaftaran': siswa['nomor_pendaftaran'],
            'nama': siswa['nama'],
            'usia': round(siswa['usia'], 2)
        })
    
    db.commit()
    
    hasil['total_diterima'] = len(diterima)
    hasil['total_ditolak'] = len(ditolak_usia) + len(ditolak_kuota)
    
    return hasil

def cek_hasil_seleksi(
    db: Session,
    nik: str,
    tanggal_lahir: str,
    tahun_ajaran: Optional[str] = "2024/2025"
) -> Optional[dict]:
    """
    Cek hasil seleksi berdasarkan NIK dan tanggal lahir (public endpoint)
    
    Args:
        db: Database session
        nik: NIK siswa
        tanggal_lahir: Tanggal lahir (format: YYYY-MM-DD atau date object)
        tahun_ajaran: Tahun ajaran (optional)
    
    Returns:
        Dictionary dengan hasil seleksi atau None jika tidak ditemukan
    """
    
    # Convert tanggal_lahir string ke date object jika perlu
    if isinstance(tanggal_lahir, str):
        tanggal_lahir_date = date.fromisoformat(tanggal_lahir)
    else:
        tanggal_lahir_date = tanggal_lahir
    
    # Query siswa berdasarkan NIK dan tanggal lahir
    query = """
        SELECT 
            s.id,
            s.nik,
            s.nama_lengkap,
            s.jenis_kelamin,
            s.tempat_lahir,
            s.tanggal_lahir,
            p.id_pendaftaran,
            p.nomor_pendaftaran,
            p.tahun_ajaran,
            p.tanggal_daftar,
            p.status,
            p.catatan,
            p.verified_at,
            a.jarak_km,
            a.desa,
            a.kecamatan,
            a.kabupaten
        FROM siswa s
        LEFT JOIN pendaftaran p ON s.id = p.id_siswa
        LEFT JOIN alamat a ON s.id = a.id_siswa
        WHERE s.nik = :nik
        AND s.tanggal_lahir = :tanggal_lahir
    """
    
    params = {
        'nik': nik,
        'tanggal_lahir': tanggal_lahir_date
    }
    
    # Filter by tahun_ajaran jika ada
    if tahun_ajaran:
        query += " AND p.tahun_ajaran = :tahun_ajaran"
        params['tahun_ajaran'] = tahun_ajaran
    
    result = db.execute(text(query), params).fetchone()
    
    if not result:
        return None
    
    # Parse result
    siswa_id = result[0]
    nik_db = result[1]
    nama_lengkap = result[2]
    jenis_kelamin = result[3]
    tempat_lahir = result[4]
    tanggal_lahir_db = result[5]
    id_pendaftaran = result[6]
    nomor_pendaftaran = result[7]
    tahun_ajaran_db = result[8]
    tanggal_daftar = result[9]
    status = result[10]
    catatan = result[11]
    verified_at = result[12]
    jarak_km = result[13]
    desa = result[14]
    kecamatan = result[15]
    kabupaten = result[16]
    
    # Hitung usia pada 1 Juli
    usia = calculate_age_on_july_1st(tanggal_lahir_db, tahun_ajaran_db or tahun_ajaran)
    
    # Tentukan status penerimaan
    if status == 'verified':
        status_penerimaan = 'diterima'
        status_label = 'DITERIMA'
        status_class = 'success'
        pesan = f'Selamat! Anda diterima sebagai siswa baru tahun ajaran {tahun_ajaran_db}.'
    elif status == 'rejected':
        status_penerimaan = 'ditolak'
        status_label = 'DITOLAK'
        status_class = 'danger'
        pesan = catatan or 'Mohon maaf, Anda belum dapat diterima pada tahun ajaran ini.'
    else:  # pending
        status_penerimaan = 'pending'
        status_label = 'MENUNGGU'
        status_class = 'warning'
        pesan = 'Pendaftaran Anda sedang dalam proses verifikasi. Silakan cek kembali nanti.'
    
    return {
        'status_penerimaan': status_penerimaan,
        'status_label': status_label,
        'status_class': status_class,
        'pesan': pesan,
        'data': {
            'nomor_pendaftaran': nomor_pendaftaran,
            'nama_lengkap': nama_lengkap,
            'nik': nik_db,
            'jenis_kelamin': 'Laki-laki' if jenis_kelamin == 'L' else 'Perempuan',
            'tempat_lahir': tempat_lahir,
            'tanggal_lahir': str(tanggal_lahir_db),
            'usia': round(usia, 2),
            'tahun_ajaran': tahun_ajaran_db,
            'tanggal_daftar': str(tanggal_daftar) if tanggal_daftar else None,
            'tanggal_verifikasi': str(verified_at) if verified_at else None,
            'jarak_km': round(jarak_km, 2) if jarak_km else None,
            'alamat_singkat': f"{desa}, {kecamatan}, {kabupaten}" if desa else None
        }
    }
