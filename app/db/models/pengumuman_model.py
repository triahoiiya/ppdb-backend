from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Enum
from sqlalchemy.sql import func
from app.db.base_admin import BaseAdmin

class Pengumuman(BaseAdmin):
    __tablename__ = "pengumuman"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    judul = Column(String(200), nullable=False)
    pesan = Column(Text, nullable=False)
    tipe = Column(Enum('info', 'warning', 'success', 'danger', name='tipe_pengumuman_enum'), default='info')
    icon = Column(String(10), default='📢')
    is_active = Column(Boolean, default=True, index=True)
    urutan = Column(Integer, default=0, index=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
