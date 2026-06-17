from sqlalchemy import Column, Integer, String, Date, DateTime, Enum, Text
from datetime import datetime
import enum
from app.db.base import Base

class JenisKelamin(str, enum.Enum):
    L = "L"
    P = "P"

class StatusVerifikasi(str, enum.Enum):
    pending = "pending"
    verified = "verified"
    rejected = "rejected"

class Siswa(Base):
    __tablename__ = "siswa"

    id = Column(Integer, primary_key=True, index=True)
    
    # Data Pribadi Siswa (ONLY personal data, no process fields)
    nik = Column(String(16), unique=True, nullable=False, index=True)
    nama_lengkap = Column(String(200), nullable=False)
    jenis_kelamin = Column(Enum(JenisKelamin), nullable=False)
    agama = Column(String(50), nullable=False)
    tempat_lahir = Column(String(100), nullable=False)
    tanggal_lahir = Column(Date, nullable=False)
    
    # Status pendaftaran
    status = Column(Enum(StatusVerifikasi), default=StatusVerifikasi.pending, nullable=False, index=True)
    tanggal_daftar = Column(DateTime, default=datetime.utcnow)
    tanggal_verifikasi = Column(DateTime, nullable=True)
    catatan = Column(Text, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Siswa {self.nama_lengkap} - {self.nik}>"

