from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.db.models.siswa_model import StatusVerifikasi
from . import schema, service
from datetime import datetime

router = APIRouter()

# IMPORTANT: Specific routes MUST come BEFORE path parameters like /{siswa_id}

@router.get("/statistics")
def get_statistics(db: Session = Depends(get_db)):
    """Get dashboard statistics"""
    return service.get_statistics(db)

@router.get("/check-nik/{nik}")
def check_nik(nik: str, db: Session = Depends(get_db)):
    """Check if NIK already exists"""
    existing = service.get_siswa_by_nik(db, nik)
    if existing:
        return {
            "exists": True,
            "nama": existing.nama_lengkap,
            "status": existing.status
        }
    return {"exists": False}

@router.post("/register")
def register_siswa(data: schema.PendaftarInput, db: Session = Depends(get_db)):
    """Endpoint untuk pendaftaran siswa baru dengan struktur nested"""
    # Check if NIK already exists
    existing_nik = service.get_siswa_by_nik(db, data.siswa.nik)
    if existing_nik:
        raise HTTPException(
            status_code=400, 
            detail=f"NIK {data.siswa.nik} sudah terdaftar atas nama {existing_nik.nama_lengkap}. Satu NIK hanya dapat digunakan untuk satu pendaftaran."
        )
    
    # Create siswa from nested data
    siswa = service.create_siswa_from_pendaftar(db, data)
    
    return {
        "message": "Pendaftaran berhasil",
        "id": siswa.id,
        "nik": siswa.nik,
        "nama": siswa.nama_lengkap,
        "status": siswa.status
    }

@router.get("/")
def get_all_siswa(
    page: int = 1,
    per_page: int = 10,
    status: str = None,
    search: str = None,
    db: Session = Depends(get_db)
):
    """Get all siswa with pagination and filters"""
    skip = (page - 1) * per_page
    siswa_list, total = service.get_siswa_list(
        db, 
        skip=skip, 
        limit=per_page,
        status=status,
        search=search
    )
    
    return {
        "data": siswa_list,
        "total": total,
        "page": page,
        "per_page": per_page,
        "total_pages": (total + per_page - 1) // per_page
    }

@router.get("/{siswa_id}", response_model=schema.SiswaResponse)
def get_siswa_by_id(siswa_id: int, db: Session = Depends(get_db)):
    """Get siswa by ID"""
    siswa = service.get_siswa_by_id(db, siswa_id)
    if not siswa:
        raise HTTPException(status_code=404, detail="Siswa not found")
    return siswa

@router.post("/", response_model=schema.SiswaResponse)
def create_siswa(siswa: schema.SiswaCreate, db: Session = Depends(get_db)):
    """Create new siswa"""
    existing = service.get_siswa_by_nik(db, siswa.nik)
    if existing:
        raise HTTPException(status_code=400, detail="NIK already registered")
    
    return service.create_siswa(db, siswa)

@router.put("/{siswa_id}", response_model=schema.SiswaResponse)
def update_siswa(
    siswa_id: int,
    siswa: schema.SiswaUpdate,
    db: Session = Depends(get_db)
):
    """Update siswa"""
    updated = service.update_siswa(db, siswa_id, siswa)
    if not updated:
        raise HTTPException(status_code=404, detail="Siswa not found")
    return updated

@router.delete("/{siswa_id}")
def delete_siswa(siswa_id: int, db: Session = Depends(get_db)):
    """Delete siswa"""
    deleted = service.delete_siswa(db, siswa_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Siswa not found")
    return {"message": "Siswa deleted successfully"}

@router.patch("/{siswa_id}/verify")
def verify_siswa(
    siswa_id: int,
    request: schema.VerifyRequest,
    db: Session = Depends(get_db)
):
    """Verify/approve siswa"""
    siswa = service.get_siswa_by_id(db, siswa_id)
    if not siswa:
        raise HTTPException(status_code=404, detail="Siswa not found")
    
    siswa.status = StatusVerifikasi.verified
    siswa.tanggal_verifikasi = datetime.utcnow()
    if request.catatan:
        siswa.catatan = request.catatan
    
    db.commit()
    db.refresh(siswa)
    
    return {
        "message": "Siswa berhasil diverifikasi",
        "data": siswa
    }

@router.patch("/{siswa_id}/reject")
def reject_siswa(
    siswa_id: int,
    request: schema.RejectRequest,
    db: Session = Depends(get_db)
):
    """Reject siswa"""
    siswa = service.get_siswa_by_id(db, siswa_id)
    if not siswa:
        raise HTTPException(status_code=404, detail="Siswa not found")
    
    siswa.status = StatusVerifikasi.rejected
    siswa.catatan = request.catatan
    
    db.commit()
    db.refresh(siswa)
    
    return {
        "message": "Siswa ditolak",
        "data": siswa
    }
