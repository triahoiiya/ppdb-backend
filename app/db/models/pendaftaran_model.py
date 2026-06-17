from sqlalchemy import Column, Integer, String, DateTime, Text, Enum, ForeignKey
from sqlalchemy.sql import func
from app.db.base import Base

class Pendaftaran(Base):
    __tablename__ = "pendaftaran"
    
    id_pendaftaran = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_siswa = Column(Integer, ForeignKey("siswa.id", ondelete="CASCADE"), nullable=False)
    tahun_ajaran = Column(String(9), nullable=False, index=True, comment="Format: 2024/2025")
    nomor_pendaftaran = Column(String(20), unique=True, nullable=False)
    tanggal_daftar = Column(DateTime, server_default=func.now())
    status = Column(Enum('pending', 'verified', 'rejected', name='status_enum'), default='pending', index=True)
    catatan = Column(Text, nullable=True)
    verified_by = Column(Integer, nullable=True)
    verified_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
