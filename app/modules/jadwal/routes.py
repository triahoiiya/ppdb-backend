"""
Routes untuk manajemen jadwal PPDB
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session_admin import get_db_admin
from app.db.models.jadwal_model import JadwalPPDB
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

router = APIRouter()

class JadwalCreate(BaseModel):
    tahun_ajaran: str
    tanggal_mulai: datetime
    tanggal_selesai: datetime
    tanggal_pengumuman: Optional[datetime] = None
    tanggal_daftar_ulang_mulai: Optional[datetime] = None
    tanggal_daftar_ulang_selesai: Optional[datetime] = None
    dokumen_daftar_ulang: Optional[str] = None
    status: str = 'active'
    keterangan: Optional[str] = None

class JadwalUpdate(BaseModel):
    tahun_ajaran: Optional[str] = None
    tanggal_mulai: Optional[datetime] = None
    tanggal_selesai: Optional[datetime] = None
    tanggal_pengumuman: Optional[datetime] = None
    tanggal_daftar_ulang_mulai: Optional[datetime] = None
    tanggal_daftar_ulang_selesai: Optional[datetime] = None
    dokumen_daftar_ulang: Optional[str] = None
    status: Optional[str] = None
    keterangan: Optional[str] = None

@router.get("/")
def get_all_jadwal(db: Session = Depends(get_db_admin)):
    """Get all jadwal PPDB"""
    jadwal = db.query(JadwalPPDB).order_by(JadwalPPDB.id.desc()).all()
    return {
        "data": [
            {
                "id": j.id,
                "tahun_ajaran": j.tahun_ajaran,
                "tanggal_mulai": j.tanggal_mulai.isoformat() if j.tanggal_mulai else None,
                "tanggal_selesai": j.tanggal_selesai.isoformat() if j.tanggal_selesai else None,
                "tanggal_pengumuman": j.tanggal_pengumuman.isoformat() if hasattr(j, 'tanggal_pengumuman') and j.tanggal_pengumuman else None,
                "tanggal_daftar_ulang_mulai": j.tanggal_daftar_ulang_mulai.isoformat() if hasattr(j, 'tanggal_daftar_ulang_mulai') and j.tanggal_daftar_ulang_mulai else None,
                "tanggal_daftar_ulang_selesai": j.tanggal_daftar_ulang_selesai.isoformat() if hasattr(j, 'tanggal_daftar_ulang_selesai') and j.tanggal_daftar_ulang_selesai else None,
                "dokumen_daftar_ulang": j.dokumen_daftar_ulang if hasattr(j, 'dokumen_daftar_ulang') else None,
                "status": j.status,
                "keterangan": j.keterangan,
                "created_at": j.created_at.isoformat() if j.created_at else None,
                "updated_at": j.updated_at.isoformat() if j.updated_at else None,
            }
            for j in jadwal
        ]
    }

@router.get("/{jadwal_id}")
def get_jadwal_by_id(jadwal_id: int, db: Session = Depends(get_db_admin)):
    """Get jadwal by ID"""
    jadwal = db.query(JadwalPPDB).filter(JadwalPPDB.id == jadwal_id).first()
    if not jadwal:
        raise HTTPException(status_code=404, detail="Jadwal tidak ditemukan")
    
    return {
        "data": {
            "id": jadwal.id,
            "tahun_ajaran": jadwal.tahun_ajaran,
            "tanggal_mulai": jadwal.tanggal_mulai.isoformat() if jadwal.tanggal_mulai else None,
            "tanggal_selesai": jadwal.tanggal_selesai.isoformat() if jadwal.tanggal_selesai else None,
            "status": jadwal.status,
            "keterangan": jadwal.keterangan,
            "created_at": jadwal.created_at.isoformat() if jadwal.created_at else None,
            "updated_at": jadwal.updated_at.isoformat() if jadwal.updated_at else None,
        }
    }

@router.post("/")
def create_jadwal(data: JadwalCreate, db: Session = Depends(get_db_admin)):
    """Create new jadwal PPDB"""
    # Check if tahun_ajaran already exists
    existing = db.query(JadwalPPDB).filter(JadwalPPDB.tahun_ajaran == data.tahun_ajaran).first()
    if existing:
        raise HTTPException(status_code=400, detail=f"Jadwal untuk tahun ajaran {data.tahun_ajaran} sudah ada")
    
    jadwal_data = {
        'tahun_ajaran': data.tahun_ajaran,
        'tanggal_mulai': data.tanggal_mulai,
        'tanggal_selesai': data.tanggal_selesai,
        'status': data.status,
        'keterangan': data.keterangan
    }
    
    # Add optional fields if they exist in the model
    if data.tanggal_pengumuman is not None:
        jadwal_data['tanggal_pengumuman'] = data.tanggal_pengumuman
    if data.tanggal_daftar_ulang_mulai is not None:
        jadwal_data['tanggal_daftar_ulang_mulai'] = data.tanggal_daftar_ulang_mulai
    if data.tanggal_daftar_ulang_selesai is not None:
        jadwal_data['tanggal_daftar_ulang_selesai'] = data.tanggal_daftar_ulang_selesai
    if data.dokumen_daftar_ulang is not None:
        jadwal_data['dokumen_daftar_ulang'] = data.dokumen_daftar_ulang
    
    jadwal = JadwalPPDB(**jadwal_data)
    
    db.add(jadwal)
    db.commit()
    db.refresh(jadwal)
    
    return {
        "message": "Jadwal berhasil dibuat",
        "data": {
            "id": jadwal.id,
            "tahun_ajaran": jadwal.tahun_ajaran,
            "tanggal_mulai": jadwal.tanggal_mulai.isoformat() if jadwal.tanggal_mulai else None,
            "tanggal_selesai": jadwal.tanggal_selesai.isoformat() if jadwal.tanggal_selesai else None,
            "tanggal_pengumuman": jadwal.tanggal_pengumuman.isoformat() if hasattr(jadwal, 'tanggal_pengumuman') and jadwal.tanggal_pengumuman else None,
            "tanggal_daftar_ulang_mulai": jadwal.tanggal_daftar_ulang_mulai.isoformat() if hasattr(jadwal, 'tanggal_daftar_ulang_mulai') and jadwal.tanggal_daftar_ulang_mulai else None,
            "tanggal_daftar_ulang_selesai": jadwal.tanggal_daftar_ulang_selesai.isoformat() if hasattr(jadwal, 'tanggal_daftar_ulang_selesai') and jadwal.tanggal_daftar_ulang_selesai else None,
            "dokumen_daftar_ulang": jadwal.dokumen_daftar_ulang if hasattr(jadwal, 'dokumen_daftar_ulang') else None,
            "status": jadwal.status,
            "keterangan": jadwal.keterangan,
        }
    }

@router.put("/{jadwal_id}")
def update_jadwal(jadwal_id: int, data: JadwalUpdate, db: Session = Depends(get_db_admin)):
    """Update jadwal PPDB"""
    jadwal = db.query(JadwalPPDB).filter(JadwalPPDB.id == jadwal_id).first()
    if not jadwal:
        raise HTTPException(status_code=404, detail="Jadwal tidak ditemukan")
    
    # Update fields if provided
    if data.tahun_ajaran is not None:
        # Check if new tahun_ajaran conflicts with existing
        existing = db.query(JadwalPPDB).filter(
            JadwalPPDB.tahun_ajaran == data.tahun_ajaran,
            JadwalPPDB.id != jadwal_id
        ).first()
        if existing:
            raise HTTPException(status_code=400, detail=f"Jadwal untuk tahun ajaran {data.tahun_ajaran} sudah ada")
        jadwal.tahun_ajaran = data.tahun_ajaran
    
    if data.tanggal_mulai is not None:
        jadwal.tanggal_mulai = data.tanggal_mulai
    
    if data.tanggal_selesai is not None:
        jadwal.tanggal_selesai = data.tanggal_selesai
    
    if data.status is not None:
        jadwal.status = data.status
    
    if data.keterangan is not None:
        jadwal.keterangan = data.keterangan
    
    if data.tanggal_pengumuman is not None:
        if hasattr(jadwal, 'tanggal_pengumuman'):
            jadwal.tanggal_pengumuman = data.tanggal_pengumuman
    
    if data.tanggal_daftar_ulang_mulai is not None:
        if hasattr(jadwal, 'tanggal_daftar_ulang_mulai'):
            jadwal.tanggal_daftar_ulang_mulai = data.tanggal_daftar_ulang_mulai
    
    if data.tanggal_daftar_ulang_selesai is not None:
        if hasattr(jadwal, 'tanggal_daftar_ulang_selesai'):
            jadwal.tanggal_daftar_ulang_selesai = data.tanggal_daftar_ulang_selesai
    
    if data.dokumen_daftar_ulang is not None:
        if hasattr(jadwal, 'dokumen_daftar_ulang'):
            jadwal.dokumen_daftar_ulang = data.dokumen_daftar_ulang
    
    db.commit()
    db.refresh(jadwal)
    
    return {
        "message": "Jadwal berhasil diupdate",
        "data": {
            "id": jadwal.id,
            "tahun_ajaran": jadwal.tahun_ajaran,
            "tanggal_mulai": jadwal.tanggal_mulai.isoformat() if jadwal.tanggal_mulai else None,
            "tanggal_selesai": jadwal.tanggal_selesai.isoformat() if jadwal.tanggal_selesai else None,
            "tanggal_pengumuman": jadwal.tanggal_pengumuman.isoformat() if hasattr(jadwal, 'tanggal_pengumuman') and jadwal.tanggal_pengumuman else None,
            "tanggal_daftar_ulang_mulai": jadwal.tanggal_daftar_ulang_mulai.isoformat() if hasattr(jadwal, 'tanggal_daftar_ulang_mulai') and jadwal.tanggal_daftar_ulang_mulai else None,
            "tanggal_daftar_ulang_selesai": jadwal.tanggal_daftar_ulang_selesai.isoformat() if hasattr(jadwal, 'tanggal_daftar_ulang_selesai') and jadwal.tanggal_daftar_ulang_selesai else None,
            "dokumen_daftar_ulang": jadwal.dokumen_daftar_ulang if hasattr(jadwal, 'dokumen_daftar_ulang') else None,
            "status": jadwal.status,
            "keterangan": jadwal.keterangan,
        }
    }

@router.delete("/{jadwal_id}")
def delete_jadwal(jadwal_id: int, db: Session = Depends(get_db_admin)):
    """Delete jadwal PPDB"""
    jadwal = db.query(JadwalPPDB).filter(JadwalPPDB.id == jadwal_id).first()
    if not jadwal:
        raise HTTPException(status_code=404, detail="Jadwal tidak ditemukan")
    
    db.delete(jadwal)
    db.commit()
    
    return {"message": "Jadwal berhasil dihapus"}
