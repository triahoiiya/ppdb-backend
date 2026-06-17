from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from . import schema, service

router = APIRouter()

@router.get("/", response_model=List[schema.SiswaResponse])
def get_all_siswa(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all siswa with pagination"""
    siswa = service.get_siswa_list(db, skip=skip, limit=limit)
    return siswa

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
    # Check if NISN already exists
    existing = service.get_siswa_by_nisn(db, siswa.nisn)
    if existing:
        raise HTTPException(status_code=400, detail="NISN already registered")
    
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
