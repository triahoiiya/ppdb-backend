from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

from app.db.session_admin import get_db_admin
from app.db.models.konten_model import PesanKontak
from app.utils.response import success_response, error_response
from app.core.security import get_current_user
from app.utils.email import send_reply_email

router = APIRouter(tags=["Pesan Kontak"])


# ============ SCHEMAS ============
class PesanKontakCreate(BaseModel):
    nama: str
    email: EmailStr
    pesan: str


class PesanKontakResponse(BaseModel):
    id: int
    nama: str
    email: str
    pesan: str
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True


class BalasEmailRequest(BaseModel):
    pesan_balasan: str


# ============ PUBLIC ENDPOINTS ============
@router.post("/kirim")
def kirim_pesan(
    data: PesanKontakCreate,
    db: Session = Depends(get_db_admin)
):
    """
    Endpoint publik untuk mengirim pesan dari form kontak.
    Tidak perlu login.
    """
    try:
        # Validasi input
        if not data.nama.strip():
            return error_response("Nama tidak boleh kosong", 400)
        if not data.pesan.strip():
            return error_response("Pesan tidak boleh kosong", 400)

        # Simpan pesan
        pesan_baru = PesanKontak(
            nama=data.nama.strip(),
            email=data.email.strip().lower(),
            pesan=data.pesan.strip(),
            is_read=False
        )
        db.add(pesan_baru)
        db.commit()
        db.refresh(pesan_baru)

        return success_response(
            data={"id": pesan_baru.id},
            message="Pesan berhasil dikirim. Kami akan segera menghubungi Anda."
        )

    except Exception as e:
        db.rollback()
        return error_response(f"Gagal mengirim pesan: {str(e)}", 500)


# ============ ADMIN ENDPOINTS ============
@router.get("/test/list")
def test_get_all_pesan(
    db: Session = Depends(get_db_admin)
):
    """
    Test endpoint tanpa auth untuk debugging
    """
    try:
        pesan_list = db.query(PesanKontak).order_by(PesanKontak.created_at.desc()).all()
        
        items = []
        for p in pesan_list:
            items.append({
                "id": p.id,
                "nama": p.nama,
                "email": p.email,
                "pesan": p.pesan,
                "is_read": p.is_read,
                "created_at": str(p.created_at)
            })

        return {"success": True, "data": {"items": items, "total": len(items)}}
    except Exception as e:
        import traceback
        return {"success": False, "error": str(e), "trace": traceback.format_exc()}


@router.get("/admin/list")
def get_all_pesan(
    skip: int = 0,
    limit: int = 50,
    is_read: Optional[bool] = None,
    db: Session = Depends(get_db_admin)
    # current_user: dict = Depends(get_current_user)  # Temporarily disabled
):
    """
    Endpoint admin untuk melihat semua pesan.
    Bisa filter berdasarkan status is_read.
    """
    print("=" * 50)
    print("GET /admin/list called")
    print(f"Params - skip: {skip}, limit: {limit}, is_read: {is_read}")
    print("=" * 50)
    
    try:
        query = db.query(PesanKontak)
        
        # Filter berdasarkan status baca
        if is_read is not None:
            query = query.filter(PesanKontak.is_read == is_read)
        
        # Urutkan dari yang terbaru
        query = query.order_by(PesanKontak.created_at.desc())
        
        # Hitung total
        total = query.count()
        print(f"Total pesan found: {total}")
        
        # Pagination
        pesan_list = query.offset(skip).limit(limit).all()
        print(f"Pesan list count: {len(pesan_list)}")
        
        # Hitung jumlah belum dibaca
        unread_count = db.query(PesanKontak).filter(PesanKontak.is_read == False).count()
        print(f"Unread count: {unread_count}")

        # Convert to dict manually to avoid from_orm issues
        items = []
        for p in pesan_list:
            items.append({
                "id": p.id,
                "nama": p.nama,
                "email": p.email,
                "pesan": p.pesan,
                "is_read": p.is_read,
                "created_at": p.created_at.isoformat() if p.created_at else None
            })

        result = {
            "items": items,
            "total": total,
            "unread_count": unread_count,
            "skip": skip,
            "limit": limit
        }
        print(f"Returning result: {result}")
        return success_response(data=result)

    except Exception as e:
        import traceback
        print("Error in get_all_pesan:", traceback.format_exc())
        return error_response(f"Gagal mengambil data pesan: {str(e)}", 500)


@router.get("/admin/{pesan_id}")
def get_pesan_detail(
    pesan_id: int,
    db: Session = Depends(get_db_admin)
    # current_user: dict = Depends(get_current_user)  # Temporarily disabled
):
    """
    Endpoint admin untuk melihat detail pesan.
    Otomatis menandai pesan sebagai sudah dibaca.
    """
    try:
        pesan = db.query(PesanKontak).filter(PesanKontak.id == pesan_id).first()
        
        if not pesan:
            return error_response("Pesan tidak ditemukan", 404)
        
        # Tandai sebagai sudah dibaca
        if not pesan.is_read:
            pesan.is_read = True
            db.commit()
            db.refresh(pesan)

        # Convert to dict manually
        result = {
            "id": pesan.id,
            "nama": pesan.nama,
            "email": pesan.email,
            "pesan": pesan.pesan,
            "is_read": pesan.is_read,
            "created_at": pesan.created_at.isoformat() if pesan.created_at else None
        }

        return success_response(data=result)

    except Exception as e:
        db.rollback()
        return error_response(f"Gagal mengambil detail pesan: {str(e)}", 500)


@router.patch("/admin/{pesan_id}/toggle-read")
def toggle_read_status(
    pesan_id: int,
    db: Session = Depends(get_db_admin)
    # current_user: dict = Depends(get_current_user)  # Temporarily disabled
):
    """
    Endpoint admin untuk toggle status baca pesan.
    """
    try:
        pesan = db.query(PesanKontak).filter(PesanKontak.id == pesan_id).first()
        
        if not pesan:
            return error_response("Pesan tidak ditemukan", 404)
        
        # Toggle status
        pesan.is_read = not pesan.is_read
        db.commit()
        db.refresh(pesan)

        # Convert to dict manually
        result = {
            "id": pesan.id,
            "nama": pesan.nama,
            "email": pesan.email,
            "pesan": pesan.pesan,
            "is_read": pesan.is_read,
            "created_at": pesan.created_at.isoformat() if pesan.created_at else None
        }

        return success_response(
            data=result,
            message=f"Pesan ditandai sebagai {'sudah dibaca' if pesan.is_read else 'belum dibaca'}"
        )

    except Exception as e:
        db.rollback()
        return error_response(f"Gagal mengubah status pesan: {str(e)}", 500)


@router.delete("/admin/{pesan_id}")
def delete_pesan(
    pesan_id: int,
    db: Session = Depends(get_db_admin)
    # current_user: dict = Depends(get_current_user)  # Temporarily disabled
):
    """
    Endpoint admin untuk menghapus pesan.
    """
    try:
        pesan = db.query(PesanKontak).filter(PesanKontak.id == pesan_id).first()
        
        if not pesan:
            return error_response("Pesan tidak ditemukan", 404)
        
        db.delete(pesan)
        db.commit()

        return success_response(
            message="Pesan berhasil dihapus"
        )

    except Exception as e:
        db.rollback()
        return error_response(f"Gagal menghapus pesan: {str(e)}", 500)


@router.post("/admin/{pesan_id}/balas")
def balas_pesan_via_email(
    pesan_id: int,
    data: BalasEmailRequest,
    db: Session = Depends(get_db_admin)
    # current_user: dict = Depends(get_current_user)  # Temporarily disabled
):
    """
    Endpoint admin untuk membalas pesan via email.
    Email akan dikirim langsung ke pengirim pesan.
    """
    try:
        # Ambil data pesan
        pesan = db.query(PesanKontak).filter(PesanKontak.id == pesan_id).first()
        
        if not pesan:
            return error_response("Pesan tidak ditemukan", 404)
        
        # Validasi balasan tidak kosong
        if not data.pesan_balasan.strip():
            return error_response("Pesan balasan tidak boleh kosong", 400)
        
        # Kirim email
        success = send_reply_email(
            to_email=pesan.email,
            to_name=pesan.nama,
            reply_message=data.pesan_balasan.strip(),
            original_message=pesan.pesan
        )
        
        if not success:
            return error_response("Gagal mengirim email. Silakan coba lagi.", 500)
        
        # Tandai pesan sebagai sudah dibaca
        if not pesan.is_read:
            pesan.is_read = True
            db.commit()

        return success_response(
            message=f"Balasan berhasil dikirim ke {pesan.email}"
        )

    except Exception as e:
        db.rollback()
        return error_response(f"Gagal mengirim balasan: {str(e)}", 500)
