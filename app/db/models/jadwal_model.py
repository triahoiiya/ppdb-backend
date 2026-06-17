from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from app.db.base_admin import BaseAdmin
from datetime import datetime

class JadwalPPDB(BaseAdmin):
    __tablename__ = "jadwal_ppdb"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    tahun_ajaran = Column(String(9), unique=True, nullable=False, index=True, comment="Format: 2024/2025")
    tanggal_mulai = Column(DateTime, nullable=False, comment="Tanggal mulai pendaftaran")
    tanggal_selesai = Column(DateTime, nullable=False, comment="Tanggal selesai pendaftaran")
    tanggal_pengumuman = Column(DateTime, nullable=True, comment="Tanggal pengumuman hasil seleksi mulai")
    tanggal_pengumuman_selesai = Column(DateTime, nullable=True, comment="Tanggal pengumuman hasil seleksi selesai")
    dokumen_daftar_ulang = Column(Text, nullable=True, comment="Daftar dokumen yang perlu dibawa untuk daftar ulang")
    status = Column(String(20), default='active', comment="Status jadwal: active, inactive")
    keterangan = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    def is_open(self) -> bool:
        """Check if registration is currently open"""
        now = datetime.now()
        return self.tanggal_mulai <= now <= self.tanggal_selesai
    
    def is_hasil_available(self) -> bool:
        """Check if hasil seleksi is available for checking"""
        if not self.tanggal_pengumuman:
            return False
        now = datetime.now()
        if self.tanggal_pengumuman_selesai:
            return self.tanggal_pengumuman <= now <= self.tanggal_pengumuman_selesai
        return now >= self.tanggal_pengumuman
    
    def get_status_info(self) -> dict:
        """Get detailed status information"""
        now = datetime.now()
        
        if now < self.tanggal_mulai:
            return {
                'is_open': False,
                'status': 'belum_buka',
                'message': f'Pendaftaran akan dibuka pada {self.tanggal_mulai.strftime("%d %B %Y")}',
                'tanggal_buka': self.tanggal_mulai
            }
        elif now > self.tanggal_selesai:
            return {
                'is_open': False,
                'status': 'sudah_tutup',
                'message': 'Pendaftaran telah ditutup',
                'tanggal_tutup': self.tanggal_selesai
            }
        else:
            return {
                'is_open': True,
                'status': 'buka',
                'message': f'Pendaftaran dibuka sampai {self.tanggal_selesai.strftime("%d %B %Y")}',
                'tanggal_tutup': self.tanggal_selesai
            }
    
    def get_hasil_status_info(self) -> dict:
        """Get hasil seleksi availability status"""
        if not self.tanggal_pengumuman:
            return {
                'is_available': False,
                'status': 'belum_diatur',
                'message': 'Jadwal pengumuman hasil belum diatur'
            }
        
        now = datetime.now()
        
        if now < self.tanggal_pengumuman:
            return {
                'is_available': False,
                'status': 'belum_buka',
                'message': f'Hasil seleksi akan diumumkan pada {self.tanggal_pengumuman.strftime("%d %B %Y")}',
                'tanggal_buka': self.tanggal_pengumuman
            }
        elif self.tanggal_pengumuman_selesai and now > self.tanggal_pengumuman_selesai:
            return {
                'is_available': False,
                'status': 'sudah_tutup',
                'message': 'Periode pengecekan hasil seleksi telah ditutup',
                'tanggal_tutup': self.tanggal_pengumuman_selesai
            }
        else:
            return {
                'is_available': True,
                'status': 'buka',
                'message': 'Hasil seleksi dapat dicek'
            }

