"""
Routes untuk manajemen konten sekolah:
- Konten teks/gambar (hero, profil, visi misi)
- Data guru
- Galeri sekolah
"""
import os, shutil, uuid
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.db.session_admin import get_db_admin
from app.db.models.konten_model import KontenSekolah, Guru, GaleriSekolah, TagGaleri
from typing import Optional

router = APIRouter()

UPLOAD_DIR = "static/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def save_upload(file: UploadFile, subfolder: str = "") -> str:
    folder = os.path.join(UPLOAD_DIR, subfolder)
    os.makedirs(folder, exist_ok=True)
    ext = os.path.splitext(file.filename)[1].lower()
    filename = f"{uuid.uuid4().hex}{ext}"
    path = os.path.join(folder, filename)
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return f"/static/uploads/{subfolder}/{filename}" if subfolder else f"/static/uploads/{filename}"

def delete_file(url: str):
    if url and url.startswith("/static/"):
        path = url.lstrip("/")
        if os.path.exists(path):
            os.remove(path)

# ══════════════════════════════════════════════════════════════
#  KONTEN SEKOLAH (key-value store)
# ══════════════════════════════════════════════════════════════

@router.get("/konten")
def get_all_konten(db: Session = Depends(get_db_admin)):
    items = db.query(KontenSekolah).all()
    return {"data": [{"id": i.id, "key": i.key, "value": i.value, "image_url": i.image_url, "is_active": i.is_active} for i in items]}

@router.get("/konten/{key}")
def get_konten_by_key(key: str, db: Session = Depends(get_db_admin)):
    item = db.query(KontenSekolah).filter(KontenSekolah.key == key).first()
    if not item:
        return {"key": key, "value": None, "image_url": None}
    return {"id": item.id, "key": item.key, "value": item.value, "image_url": item.image_url}

@router.put("/konten/{key}")
def upsert_konten(
    key: str,
    value: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db_admin)
):
    item = db.query(KontenSekolah).filter(KontenSekolah.key == key).first()
    image_url = None
    if file and file.filename:
        if item and item.image_url:
            delete_file(item.image_url)
        image_url = save_upload(file, "konten")

    if item:
        if value is not None:
            item.value = value
        if image_url:
            item.image_url = image_url
    else:
        item = KontenSekolah(key=key, value=value, image_url=image_url)
        db.add(item)

    db.commit()
    db.refresh(item)
    return {"message": "Konten berhasil disimpan", "data": {"key": item.key, "value": item.value, "image_url": item.image_url}}

# ══════════════════════════════════════════════════════════════
#  GURU
# ══════════════════════════════════════════════════════════════

@router.get("/guru")
def get_all_guru(db: Session = Depends(get_db_admin)):
    items = db.query(Guru).order_by(Guru.urutan).all()
    return {"data": [{"id": g.id, "nama": g.nama, "jabatan": g.jabatan, "foto_url": g.foto_url, "urutan": g.urutan, "is_active": g.is_active} for g in items]}

@router.post("/guru")
def create_guru(
    nama: str = Form(...),
    jabatan: str = Form(...),
    urutan: int = Form(0),
    foto: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db_admin)
):
    foto_url = None
    if foto and foto.filename:
        foto_url = save_upload(foto, "guru")
    guru = Guru(nama=nama, jabatan=jabatan, urutan=urutan, foto_url=foto_url)
    db.add(guru)
    db.commit()
    db.refresh(guru)
    return {"message": "Guru berhasil ditambahkan", "data": {"id": guru.id, "nama": guru.nama, "jabatan": guru.jabatan, "foto_url": guru.foto_url}}

@router.put("/guru/{guru_id}")
def update_guru(
    guru_id: int,
    nama: str = Form(...),
    jabatan: str = Form(...),
    urutan: int = Form(0),
    foto: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db_admin)
):
    guru = db.query(Guru).filter(Guru.id == guru_id).first()
    if not guru:
        raise HTTPException(status_code=404, detail="Guru tidak ditemukan")
    guru.nama = nama
    guru.jabatan = jabatan
    guru.urutan = urutan
    if foto and foto.filename:
        if guru.foto_url:
            delete_file(guru.foto_url)
        guru.foto_url = save_upload(foto, "guru")
    db.commit()
    db.refresh(guru)
    return {"message": "Guru berhasil diupdate", "data": {"id": guru.id, "nama": guru.nama, "jabatan": guru.jabatan, "foto_url": guru.foto_url}}

@router.delete("/guru/{guru_id}")
def delete_guru(guru_id: int, db: Session = Depends(get_db_admin)):
    guru = db.query(Guru).filter(Guru.id == guru_id).first()
    if not guru:
        raise HTTPException(status_code=404, detail="Guru tidak ditemukan")
    if guru.foto_url:
        delete_file(guru.foto_url)
    db.delete(guru)
    db.commit()
    return {"message": "Guru berhasil dihapus"}

# ══════════════════════════════════════════════════════════════
#  GALERI
# ══════════════════════════════════════════════════════════════

@router.get("/galeri")
def get_galeri(kategori: Optional[str] = None, db: Session = Depends(get_db_admin)):
    q = db.query(GaleriSekolah).filter(GaleriSekolah.is_active == True)
    if kategori:
        q = q.filter(GaleriSekolah.kategori == kategori)
    items = q.order_by(GaleriSekolah.urutan).all()
    return {"data": [{"id": g.id, "judul": g.judul, "deskripsi": g.deskripsi, "image_url": g.image_url, "kategori": g.kategori, "urutan": g.urutan} for g in items]}

@router.post("/galeri")
def upload_galeri(
    judul: str = Form(...),
    deskripsi: Optional[str] = Form(None),
    kategori: str = Form("umum"),
    urutan: int = Form(0),
    foto: UploadFile = File(...),
    db: Session = Depends(get_db_admin)
):
    if not foto.filename:
        raise HTTPException(status_code=400, detail="File foto wajib diupload")
    image_url = save_upload(foto, "galeri")
    item = GaleriSekolah(judul=judul, deskripsi=deskripsi, image_url=image_url, kategori=kategori, urutan=urutan)
    db.add(item)
    db.commit()
    db.refresh(item)
    return {"message": "Foto berhasil diupload", "data": {"id": item.id, "judul": item.judul, "image_url": item.image_url}}

@router.delete("/galeri/{galeri_id}")
def delete_galeri(galeri_id: int, db: Session = Depends(get_db_admin)):
    item = db.query(GaleriSekolah).filter(GaleriSekolah.id == galeri_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Foto tidak ditemukan")
    delete_file(item.image_url)
    db.delete(item)
    db.commit()
    return {"message": "Foto berhasil dihapus"}

# ══════════════════════════════════════════════════════════════
#  EKSTRAKURIKULER
# ══════════════════════════════════════════════════════════════

from app.db.models.konten_model import Ekstrakurikuler

@router.get("/ekstrakurikuler")
def get_ekstrakurikuler(db: Session = Depends(get_db_admin)):
    items = db.query(Ekstrakurikuler).filter(Ekstrakurikuler.is_active == True).order_by(Ekstrakurikuler.urutan).all()
    return {"data": [{"id": e.id, "nama": e.nama, "deskripsi": e.deskripsi, "foto_url": e.foto_url, "urutan": e.urutan} for e in items]}

@router.post("/ekstrakurikuler")
def create_ekstrakurikuler(
    nama: str = Form(...),
    deskripsi: Optional[str] = Form(None),
    urutan: int = Form(0),
    foto: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db_admin)
):
    foto_url = None
    if foto and foto.filename:
        foto_url = save_upload(foto, "ekskul")
    item = Ekstrakurikuler(nama=nama, deskripsi=deskripsi, urutan=urutan, foto_url=foto_url)
    db.add(item)
    db.commit()
    db.refresh(item)
    return {"message": "Ekstrakurikuler berhasil ditambahkan", "data": {"id": item.id, "nama": item.nama}}

@router.put("/ekstrakurikuler/{ekskul_id}")
def update_ekstrakurikuler(
    ekskul_id: int,
    nama: str = Form(...),
    deskripsi: Optional[str] = Form(None),
    urutan: int = Form(0),
    foto: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db_admin)
):
    item = db.query(Ekstrakurikuler).filter(Ekstrakurikuler.id == ekskul_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Ekstrakurikuler tidak ditemukan")
    item.nama = nama
    item.deskripsi = deskripsi
    item.urutan = urutan
    if foto and foto.filename:
        if item.foto_url:
            delete_file(item.foto_url)
        item.foto_url = save_upload(foto, "ekskul")
    db.commit()
    db.refresh(item)
    return {"message": "Ekstrakurikuler berhasil diupdate", "data": {"id": item.id, "nama": item.nama}}

@router.delete("/ekstrakurikuler/{ekskul_id}")
def delete_ekstrakurikuler(ekskul_id: int, db: Session = Depends(get_db_admin)):
    item = db.query(Ekstrakurikuler).filter(Ekstrakurikuler.id == ekskul_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Ekstrakurikuler tidak ditemukan")
    if item.foto_url:
        delete_file(item.foto_url)
    db.delete(item)
    db.commit()
    return {"message": "Ekstrakurikuler berhasil dihapus"}

# ══════════════════════════════════════════════════════════════
#  TAG GALERI
# ══════════════════════════════════════════════════════════════

@router.get("/tag-galeri")
def get_tag_galeri(db: Session = Depends(get_db_admin)):
    """Ambil semua tag galeri yang aktif"""
    items = db.query(TagGaleri).filter(TagGaleri.is_active == True).order_by(TagGaleri.urutan).all()
    return {"data": [{"id": t.id, "nama": t.nama, "slug": t.slug, "urutan": t.urutan} for t in items]}

@router.post("/tag-galeri")
def create_tag_galeri(
    nama: str = Form(...),
    urutan: int = Form(0),
    db: Session = Depends(get_db_admin)
):
    """Buat tag galeri baru"""
    # Generate slug dari nama
    import re
    slug = re.sub(r'[^a-z0-9]+', '-', nama.lower().strip()).strip('-')
    
    # Cek duplikat
    existing = db.query(TagGaleri).filter(TagGaleri.slug == slug).first()
    if existing:
        raise HTTPException(status_code=400, detail="Tag dengan nama serupa sudah ada")
    
    item = TagGaleri(nama=nama, slug=slug, urutan=urutan)
    db.add(item)
    db.commit()
    db.refresh(item)
    return {"message": "Tag berhasil ditambahkan", "data": {"id": item.id, "nama": item.nama, "slug": item.slug}}

@router.put("/tag-galeri/{tag_id}")
def update_tag_galeri(
    tag_id: int,
    nama: str = Form(...),
    urutan: int = Form(0),
    db: Session = Depends(get_db_admin)
):
    """Update tag galeri"""
    item = db.query(TagGaleri).filter(TagGaleri.id == tag_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Tag tidak ditemukan")
    
    # Generate slug baru
    import re
    slug = re.sub(r'[^a-z0-9]+', '-', nama.lower().strip()).strip('-')
    
    # Cek duplikat (kecuali diri sendiri)
    existing = db.query(TagGaleri).filter(TagGaleri.slug == slug, TagGaleri.id != tag_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Tag dengan nama serupa sudah ada")
    
    item.nama = nama
    item.slug = slug
    item.urutan = urutan
    db.commit()
    db.refresh(item)
    return {"message": "Tag berhasil diupdate", "data": {"id": item.id, "nama": item.nama, "slug": item.slug}}

@router.delete("/tag-galeri/{tag_id}")
def delete_tag_galeri(tag_id: int, db: Session = Depends(get_db_admin)):
    """Hapus tag galeri"""
    item = db.query(TagGaleri).filter(TagGaleri.id == tag_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Tag tidak ditemukan")
    db.delete(item)
    db.commit()
    return {"message": "Tag berhasil dihapus"}
