from sqlalchemy.orm import Session
from app.db.models.siswa_model import Siswa, StatusVerifikasi
from . import schema
from typing import List, Optional
from datetime import datetime

def get_siswa_list(
    db: Session, 
    skip: int = 0, 
    limit: int = 100,
    status: Optional[str] = None,
    search: Optional[str] = None
) -> tuple[List[Siswa], int]:
    """Get list of siswa with pagination and filters"""
    query = db.query(Siswa)
    
    # Filter by status
    if status:
        query = query.filter(Siswa.status == status)
    
    # Search by name or NIK
    if search:
        query = query.filter(
            (Siswa.nama_lengkap.ilike(f"%{search}%")) | 
            (Siswa.nik.ilike(f"%{search}%"))
        )
    
    total = query.count()
    siswa = query.order_by(Siswa.tanggal_daftar.desc()).offset(skip).limit(limit).all()
    
    return siswa, total

def get_siswa_by_id(db: Session, siswa_id: int) -> Optional[Siswa]:
    """Get siswa by ID"""
    return db.query(Siswa).filter(Siswa.id == siswa_id).first()

def get_siswa_by_nik(db: Session, nik: str) -> Optional[Siswa]:
    """Get siswa by NIK"""
    return db.query(Siswa).filter(Siswa.nik == nik).first()

def create_siswa(db: Session, siswa: schema.SiswaCreate) -> Siswa:
    """Create new siswa from flat data"""
    from datetime import date
    data = siswa.model_dump()
    # Convert tanggal_lahir string to date object
    if isinstance(data.get('tanggal_lahir'), str):
        data['tanggal_lahir'] = date.fromisoformat(data['tanggal_lahir'])
    db_siswa = Siswa(**data)
    db.add(db_siswa)
    db.commit()
    db.refresh(db_siswa)
    return db_siswa

def update_siswa(db: Session, siswa_id: int, siswa: schema.SiswaUpdate) -> Optional[Siswa]:
    """Update siswa"""
    db_siswa = get_siswa_by_id(db, siswa_id)
    if not db_siswa:
        return None
    
    update_data = siswa.model_dump(exclude_unset=True)
    
    # If status changed to verified, set verification date
    if "status" in update_data and update_data["status"] == StatusVerifikasi.verified:
        update_data["tanggal_verifikasi"] = datetime.utcnow()
    
    for field, value in update_data.items():
        setattr(db_siswa, field, value)
    
    db.commit()
    db.refresh(db_siswa)
    return db_siswa

def delete_siswa(db: Session, siswa_id: int) -> bool:
    """Delete siswa"""
    db_siswa = get_siswa_by_id(db, siswa_id)
    if not db_siswa:
        return False
    
    db.delete(db_siswa)
    db.commit()
    return True

def get_statistics(db: Session) -> dict:
    """Get statistics for dashboard"""
    total = db.query(Siswa).count()
    verified = db.query(Siswa).filter(Siswa.status == StatusVerifikasi.verified).count()
    pending = db.query(Siswa).filter(Siswa.status == StatusVerifikasi.pending).count()
    rejected = db.query(Siswa).filter(Siswa.status == StatusVerifikasi.rejected).count()
    
    return {
        "total": total,
        "verified": verified,
        "pending": pending,
        "rejected": rejected
    }

def create_siswa_from_pendaftar(db: Session, data: schema.PendaftarInput) -> Siswa:
    """
    Create siswa from nested pendaftar data.
    Saves to separate normalized tables: siswa, alamat, orang_tua, wali, prestasi.
    """
    from datetime import date
    from sqlalchemy import text
    
    # Convert tanggal_lahir string ke date object
    tanggal_lahir = data.siswa.tanggal_lahir
    if isinstance(tanggal_lahir, str):
        tanggal_lahir = date.fromisoformat(tanggal_lahir)
    
    # 1. Create siswa (main table) - ONLY personal data
    db_siswa = Siswa(
        nik=data.siswa.nik,
        nama_lengkap=data.siswa.nama_lengkap,
        jenis_kelamin=data.siswa.jenis_kelamin,
        agama=data.siswa.agama,
        tempat_lahir=data.siswa.tempat_lahir,
        tanggal_lahir=tanggal_lahir,
        status=StatusVerifikasi.pending
    )
    
    db.add(db_siswa)
    db.commit()
    db.refresh(db_siswa)
    
    # 2. Insert into alamat table
    db.execute(text("""
        INSERT INTO alamat (id_siswa, alamat, rt, rw, desa, kecamatan, kabupaten, provinsi, kode_pos)
        VALUES (:id_siswa, :alamat, :rt, :rw, :desa, :kecamatan, :kabupaten, :provinsi, :kode_pos)
    """), {
        'id_siswa': db_siswa.id,
        'alamat': data.alamat.alamat,
        'rt': data.alamat.rt,
        'rw': data.alamat.rw,
        'desa': data.alamat.desa,
        'kecamatan': data.alamat.kecamatan,
        'kabupaten': data.alamat.kabupaten,
        'provinsi': data.alamat.provinsi,
        'kode_pos': data.alamat.kode_pos
    })
    
    # 3. Insert into orang_tua table
    for ot in data.orang_tua:
        db.execute(text("""
            INSERT INTO orang_tua (id_siswa, jenis, nama, nik, tahun_lahir, pendidikan, pekerjaan, penghasilan)
            VALUES (:id_siswa, :jenis, :nama, :nik, :tahun_lahir, :pendidikan, :pekerjaan, :penghasilan)
        """), {
            'id_siswa': db_siswa.id,
            'jenis': ot.jenis,
            'nama': ot.nama,
            'nik': ot.nik,
            'tahun_lahir': ot.tahun_lahir,
            'pendidikan': ot.pendidikan,
            'pekerjaan': ot.pekerjaan,
            'penghasilan': ot.penghasilan
        })
    
    # 4. Insert into wali table (if exists)
    if data.wali and data.wali.nama:
        db.execute(text("""
            INSERT INTO wali (id_siswa, nama, nik, pendidikan, pekerjaan, penghasilan)
            VALUES (:id_siswa, :nama, :nik, :pendidikan, :pekerjaan, :penghasilan)
        """), {
            'id_siswa': db_siswa.id,
            'nama': data.wali.nama,
            'nik': data.wali.nik,
            'pendidikan': data.wali.pendidikan,
            'pekerjaan': data.wali.pekerjaan,
            'penghasilan': data.wali.penghasilan
        })
    
    # 5. Insert into prestasi table (if exists)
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
    
    return db_siswa
