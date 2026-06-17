from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session_admin import get_db_admin
from app.db.models.pengumuman_model import Pengumuman
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class PengumumanCreate(BaseModel):
    judul: str
    pesan: str
    tipe: str = 'info'
    icon: str = '📢'
    is_active: bool = True
    urutan: int = 0

class PengumumanUpdate(BaseModel):
    judul: Optional[str] = None
    pesan: Optional[str] = None
    tipe: Optional[str] = None
    icon: Optional[str] = None
    is_active: Optional[bool] = None
    urutan: Optional[int] = None

@router.get("/")
def get_pengumuman_list(
    active_only: bool = True,
    db: Session = Depends(get_db_admin)
):
    """
    Get list pengumuman (public endpoint)
    Default: hanya yang aktif
    """
    query = db.query(Pengumuman)
    
    if active_only:
        query = query.filter(Pengumuman.is_active == True)
    
    pengumuman = query.order_by(Pengumuman.urutan.asc()).all()
    
    return {
        "data": [
            {
                "id": p.id,
                "judul": p.judul,
                "pesan": p.pesan,
                "tipe": p.tipe,
                "icon": p.icon,
                "is_active": p.is_active,
                "urutan": p.urutan
            }
            for p in pengumuman
        ]
    }

@router.post("/")
def create_pengumuman(
    data: PengumumanCreate,
    db: Session = Depends(get_db_admin)
):
    """Create pengumuman baru (admin only)"""
    pengumuman = Pengumuman(
        judul=data.judul,
        pesan=data.pesan,
        tipe=data.tipe,
        icon=data.icon,
        is_active=data.is_active,
        urutan=data.urutan
    )
    
    db.add(pengumuman)
    db.commit()
    db.refresh(pengumuman)
    
    return {
        "message": "Pengumuman berhasil dibuat",
        "id": pengumuman.id
    }

@router.put("/{pengumuman_id}")
def update_pengumuman(
    pengumuman_id: int,
    data: PengumumanUpdate,
    db: Session = Depends(get_db_admin)
):
    """Update pengumuman (admin only)"""
    pengumuman = db.query(Pengumuman).filter(Pengumuman.id == pengumuman_id).first()
    
    if not pengumuman:
        raise HTTPException(status_code=404, detail="Pengumuman tidak ditemukan")
    
    if data.judul is not None:
        pengumuman.judul = data.judul
    if data.pesan is not None:
        pengumuman.pesan = data.pesan
    if data.tipe is not None:
        pengumuman.tipe = data.tipe
    if data.icon is not None:
        pengumuman.icon = data.icon
    if data.is_active is not None:
        pengumuman.is_active = data.is_active
    if data.urutan is not None:
        pengumuman.urutan = data.urutan
    
    db.commit()
    
    return {"message": "Pengumuman berhasil diupdate"}

@router.delete("/{pengumuman_id}")
def delete_pengumuman(
    pengumuman_id: int,
    db: Session = Depends(get_db_admin)
):
    """Delete pengumuman (admin only)"""
    pengumuman = db.query(Pengumuman).filter(Pengumuman.id == pengumuman_id).first()
    
    if not pengumuman:
        raise HTTPException(status_code=404, detail="Pengumuman tidak ditemukan")
    
    db.delete(pengumuman)
    db.commit()
    
    return {"message": "Pengumuman berhasil dihapus"}
