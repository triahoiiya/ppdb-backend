"""
Routes untuk PPDB dengan struktur database v2
Menggunakan tabel: siswa, pendaftaran, keluarga, alamat, prestasi
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from . import schema, service_v2

router = APIRouter()

@router.get("/check-nik/{nik}")
def check_nik(nik: str, db: Session = Depends(get_db)):
    """Check if NIK already exists"""
    existing = service_v2.get_siswa_by_nik(db, nik)
    if existing:
        return {
            "exists": True,
            "nama": existing.nama_lengkap,
            "status": "registered"
        }
    return {"exists": False}

@router.post("/register")
def register_pendaftaran(data: schema.PendaftaranInput, db: Session = Depends(get_db)):
    """
    Endpoint untuk pendaftaran siswa baru (Database V2)
    Insert ke: siswa, pendaftaran, alamat, keluarga, prestasi
    
    Akan mengecek jadwal PPDB terlebih dahulu
    """
    try:
        result = service_v2.create_pendaftaran(db, data)
        
        # Check if registration is closed
        if not result.get('success', True):
            if result.get('error') == 'pendaftaran_tutup':
                raise HTTPException(
                    status_code=403, 
                    detail={
                        'message': result['message'],
                        'status_info': result['status_info']
                    }
                )
        
        return result
    except HTTPException:
        # Re-raise HTTPException from service layer (includes NIK validation)
        raise
    except Exception as e:
        # Handle unexpected errors
        error_msg = str(e)
        raise HTTPException(status_code=500, detail=f"Error: {error_msg}")

@router.get("/jadwal")
def get_jadwal_ppdb(tahun_ajaran: str = "2024/2025", db: Session = Depends(get_db)):
    """
    Get jadwal PPDB untuk tahun ajaran tertentu
    Endpoint public untuk cek status pendaftaran
    """
    jadwal_info = service_v2.check_jadwal_ppdb(db, tahun_ajaran)
    return jadwal_info
@router.get("/statistics")
def get_statistics(tahun_ajaran: str = None, db: Session = Depends(get_db)):
    """
    Get dashboard statistics dari tabel pendaftaran
    Optional: filter by tahun_ajaran
    """
    return service_v2.get_statistics(db, tahun_ajaran)

@router.get("/")
def get_all_pendaftaran(
    page: int = 1,
    per_page: int = 10,
    status: str = None,
    search: str = None,
    tahun_ajaran: str = None,
    db: Session = Depends(get_db)
):
    """
    Get all pendaftaran with pagination and filters
    JOIN dengan tabel siswa untuk mendapatkan data lengkap
    """
    skip = (page - 1) * per_page
    data, total = service_v2.get_pendaftaran_list(
        db,
        skip=skip,
        limit=per_page,
        status=status,
        search=search,
        tahun_ajaran=tahun_ajaran
    )
    
    return {
        "data": data,
        "total": total,
        "page": page,
        "per_page": per_page,
        "total_pages": (total + per_page - 1) // per_page
    }

@router.get("/{siswa_id}")
def get_siswa_detail(
    siswa_id: int,
    tahun_ajaran: str = None,
    db: Session = Depends(get_db)
):
    """
    Get detail siswa lengkap dengan semua relasi:
    - Data siswa
    - Pendaftaran (status, nomor, dll)
    - Alamat
    - Keluarga (ayah, ibu, wali)
    - Prestasi
    """
    detail = service_v2.get_siswa_detail(db, siswa_id, tahun_ajaran)
    if not detail:
        raise HTTPException(status_code=404, detail="Siswa tidak ditemukan")
    return detail

@router.put("/{siswa_id}/status")
def update_status(
    siswa_id: int,
    request: schema.StatusUpdateRequest,
    tahun_ajaran: str = None,
    db: Session = Depends(get_db)
):
    """
    Update status pendaftaran (verified/rejected)
    Status disimpan di tabel pendaftaran, bukan siswa
    """
    if request.status not in ['pending', 'verified', 'rejected']:
        raise HTTPException(status_code=400, detail="Status tidak valid")
    
    result = service_v2.update_status_pendaftaran(
        db,
        siswa_id,
        request.status,
        request.catatan,
        tahun_ajaran
    )
    
    if not result:
        raise HTTPException(status_code=404, detail="Pendaftaran tidak ditemukan")
    
    return {
        "message": f"Status berhasil diubah menjadi {request.status}",
        "data": result
    }

@router.patch("/{siswa_id}/verify")
def verify_pendaftaran(
    siswa_id: int,
    catatan: str = None,
    tahun_ajaran: str = None,
    db: Session = Depends(get_db)
):
    """Shortcut untuk verify pendaftaran"""
    result = service_v2.update_status_pendaftaran(
        db, siswa_id, 'verified', catatan, tahun_ajaran
    )
    if not result:
        raise HTTPException(status_code=404, detail="Pendaftaran tidak ditemukan")
    return {"message": "Pendaftaran berhasil diverifikasi", "data": result}

@router.patch("/{siswa_id}/reject")
def reject_pendaftaran(
    siswa_id: int,
    catatan: str,
    tahun_ajaran: str = None,
    db: Session = Depends(get_db)
):
    """Shortcut untuk reject pendaftaran"""
    if not catatan:
        raise HTTPException(status_code=400, detail="Catatan wajib diisi untuk penolakan")
    
    result = service_v2.update_status_pendaftaran(
        db, siswa_id, 'rejected', catatan, tahun_ajaran
    )
    if not result:
        raise HTTPException(status_code=404, detail="Pendaftaran tidak ditemukan")
    return {"message": "Pendaftaran ditolak", "data": result}

@router.post("/seleksi/otomatis")
def proses_seleksi_otomatis(
    tahun_ajaran: str,
    kuota: int = 60,
    db: Session = Depends(get_db)
):
    """
    Proses seleksi otomatis berdasarkan kriteria:
    - Minimal usia 6 tahun pada 1 Juli
    - Prioritas usia 7 tahun (lebih tua lebih prioritas)
    - Kuota maksimal (default: 60 siswa)
    
    Query params:
    - tahun_ajaran: Tahun ajaran yang akan diseleksi (format: 2024/2025)
    - kuota: Jumlah maksimal siswa yang diterima (default: 60)
    """
    try:
        hasil = service_v2.proses_seleksi_otomatis(db, tahun_ajaran, kuota)
        return {
            "message": "Proses seleksi selesai",
            "tahun_ajaran": tahun_ajaran,
            "kuota": kuota,
            "hasil": hasil
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saat proses seleksi: {str(e)}")

@router.post("/cek-hasil")
def cek_hasil_seleksi(request: schema.CekHasilRequest, db: Session = Depends(get_db)):
    """
    Cek hasil seleksi berdasarkan NIK dan tanggal lahir (public endpoint)
    
    Body:
    - nik: NIK siswa (16 digit)
    - tanggal_lahir: Tanggal lahir (format: YYYY-MM-DD)
    - tahun_ajaran: Tahun ajaran (optional, default: tahun ajaran aktif)
    """
    try:
        hasil = service_v2.cek_hasil_seleksi(
            db, 
            request.nik, 
            request.tanggal_lahir,
            request.tahun_ajaran
        )
        
        if not hasil:
            raise HTTPException(
                status_code=404, 
                detail="Data tidak ditemukan. Pastikan NIK dan tanggal lahir sudah benar."
            )
        
        return hasil
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
