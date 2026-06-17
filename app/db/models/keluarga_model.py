from sqlalchemy import Column, Integer, String, Enum, ForeignKey, DECIMAL, DateTime
from sqlalchemy.sql import func
from app.db.base import Base

class Keluarga(Base):
    __tablename__ = "keluarga"
    
    id_keluarga = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id_siswa = Column(Integer, ForeignKey("siswa.id", ondelete="CASCADE"), nullable=False)
    hubungan = Column(Enum('ayah', 'ibu', 'wali', name='hubungan_enum'), nullable=False)
    nama = Column(String(100), nullable=False)
    nik = Column(String(16), nullable=True)
    tahun_lahir = Column(Integer, nullable=True)
    pendidikan = Column(String(50), nullable=True)
    pekerjaan = Column(String(100), nullable=True)
    penghasilan = Column(DECIMAL(15, 2), nullable=True)
    no_hp = Column(String(15), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
