from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from sqlalchemy.sql import func
from app.db.base_admin import BaseAdmin

class KontenSekolah(BaseAdmin):
    """Konten umum sekolah: hero, profil, visi misi, dll"""
    __tablename__ = "konten_sekolah"

    id          = Column(Integer, primary_key=True, autoincrement=True)
    key         = Column(String(100), unique=True, nullable=False, index=True,
                         comment="Identifier unik, e.g. hero_judul, profil_deskripsi")
    value       = Column(Text, nullable=True, comment="Nilai teks")
    image_url   = Column(String(500), nullable=True, comment="Path gambar jika ada")
    is_active   = Column(Boolean, default=True)
    created_at  = Column(DateTime, server_default=func.now())
    updated_at  = Column(DateTime, server_default=func.now(), onupdate=func.now())


class Guru(BaseAdmin):
    """Data guru dan tenaga pendidik"""
    __tablename__ = "guru"

    id          = Column(Integer, primary_key=True, autoincrement=True)
    nama        = Column(String(200), nullable=False)
    jabatan     = Column(String(100), nullable=False)
    foto_url    = Column(String(500), nullable=True)
    urutan      = Column(Integer, default=0, index=True)
    is_active   = Column(Boolean, default=True)
    created_at  = Column(DateTime, server_default=func.now())
    updated_at  = Column(DateTime, server_default=func.now(), onupdate=func.now())


class GaleriSekolah(BaseAdmin):
    """Galeri foto sekolah (ruang kelas, fasilitas, dll)"""
    __tablename__ = "galeri_sekolah"

    id          = Column(Integer, primary_key=True, autoincrement=True)
    judul       = Column(String(200), nullable=False)
    deskripsi   = Column(Text, nullable=True)
    image_url   = Column(String(500), nullable=False)
    kategori    = Column(String(50), default='umum',
                         comment="umum | ruang | fasilitas | kegiatan")
    urutan      = Column(Integer, default=0)
    is_active   = Column(Boolean, default=True)
    created_at  = Column(DateTime, server_default=func.now())
    updated_at  = Column(DateTime, server_default=func.now(), onupdate=func.now())


class Ekstrakurikuler(BaseAdmin):
    """Data ekstrakurikuler sekolah"""
    __tablename__ = "ekstrakurikuler"

    id          = Column(Integer, primary_key=True, autoincrement=True)
    nama        = Column(String(200), nullable=False)
    deskripsi   = Column(Text, nullable=True)
    foto_url    = Column(String(500), nullable=True)
    urutan      = Column(Integer, default=0, index=True)
    is_active   = Column(Boolean, default=True)
    created_at  = Column(DateTime, server_default=func.now())
    updated_at  = Column(DateTime, server_default=func.now(), onupdate=func.now())


class TagGaleri(BaseAdmin):
    """Tag/kategori untuk galeri sekolah yang bisa dikelola admin"""
    __tablename__ = "tag_galeri"

    id          = Column(Integer, primary_key=True, autoincrement=True)
    nama        = Column(String(100), nullable=False, unique=True, comment="Nama tag, e.g. Lab, Ruang Komputer, UKS")
    slug        = Column(String(100), nullable=False, unique=True, comment="URL-friendly version")
    urutan      = Column(Integer, default=0, index=True)
    is_active   = Column(Boolean, default=True)
    created_at  = Column(DateTime, server_default=func.now())
    updated_at  = Column(DateTime, server_default=func.now(), onupdate=func.now())


class PesanKontak(BaseAdmin):
    """Pesan dari pengunjung melalui form kontak"""
    __tablename__ = "pesan_kontak"

    id          = Column(Integer, primary_key=True, autoincrement=True)
    nama        = Column(String(200), nullable=False, comment="Nama pengirim")
    email       = Column(String(200), nullable=False, comment="Email pengirim")
    pesan       = Column(Text, nullable=False, comment="Isi pesan")
    is_read     = Column(Boolean, default=False, comment="Status sudah dibaca atau belum")
    created_at  = Column(DateTime, server_default=func.now())
    updated_at  = Column(DateTime, server_default=func.now(), onupdate=func.now())
