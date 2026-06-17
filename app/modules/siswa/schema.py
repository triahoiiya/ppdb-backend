from pydantic import BaseModel, Field, field_validator
from typing import List, Optional
import re

# ══════════════════════════════════════════════════════════════
# PYDANTIC MODELS (input dari form)
# ══════════════════════════════════════════════════════════════

class SiswaInput(BaseModel):
    nama_lengkap  : str = Field(..., min_length=3, max_length=100)
    nik           : str = Field(..., min_length=16, max_length=16)
    jenis_kelamin : str
    agama         : str
    tempat_lahir  : str = Field(..., min_length=2, max_length=50)
    tanggal_lahir : str
    
    @field_validator('nik')
    @classmethod
    def validate_nik(cls, v):
        """Validasi NIK harus 16 digit angka"""
        if not v.isdigit():
            raise ValueError('NIK harus berupa 16 digit angka')
        if len(v) != 16:
            raise ValueError('NIK harus 16 digit')
        return v
    
    @field_validator('nama_lengkap')
    @classmethod
    def validate_nama(cls, v):
        """Validasi nama hanya boleh huruf dan spasi"""
        if not re.match(r'^[a-zA-Z\s.\']+$', v):
            raise ValueError('Nama lengkap hanya boleh mengandung huruf, spasi, titik, dan tanda petik')
        return v.strip()
    
    @field_validator('tempat_lahir')
    @classmethod
    def validate_tempat_lahir(cls, v):
        """Validasi tempat lahir hanya boleh huruf"""
        if not re.match(r'^[a-zA-Z\s]+$', v):
            raise ValueError('Tempat lahir hanya boleh mengandung huruf dan spasi')
        return v.strip()
    
    @field_validator('jenis_kelamin')
    @classmethod
    def validate_jenis_kelamin(cls, v):
        """Validasi jenis kelamin hanya L atau P"""
        if v not in ['L', 'P', 'Laki-laki', 'Perempuan']:
            raise ValueError('Jenis kelamin harus L (Laki-laki) atau P (Perempuan)')
        return v
class AlamatInput(BaseModel):
    alamat    : str
    rt        : str
    rw        : str
    desa      : str
    kecamatan : str
    kabupaten : str
    provinsi  : str
    kode_pos  : Optional[str] = None
    jarak_km  : Optional[float] = None

class OrangTuaInput(BaseModel):
    jenis       : str   # "ayah" atau "ibu"
    nama        : str = Field(..., min_length=3, max_length=100)
    nik         : Optional[str] = None
    tahun_lahir : Optional[str] = None
    pendidikan  : Optional[str] = None
    pekerjaan   : Optional[str] = None
    penghasilan : Optional[str] = None
    
    @field_validator('nama')
    @classmethod
    def validate_nama(cls, v):
        """Validasi nama hanya boleh huruf dan spasi"""
        if not re.match(r'^[a-zA-Z\s.\']+$', v):
            raise ValueError('Nama hanya boleh mengandung huruf, spasi, titik, dan tanda petik')
        return v.strip()
    
    @field_validator('nik')
    @classmethod
    def validate_nik(cls, v):
        """Validasi NIK harus 16 digit angka (jika diisi)"""
        if v is None or v == "":
            return v
        if not v.isdigit():
            raise ValueError('NIK harus berupa 16 digit angka')
        if len(v) != 16:
            raise ValueError('NIK harus 16 digit')
        return v

class WaliInput(BaseModel):
    nama        : str = Field(..., min_length=3, max_length=100)
    nik         : Optional[str] = None
    pendidikan  : Optional[str] = None
    pekerjaan   : Optional[str] = None
    penghasilan : Optional[str] = None
    
    @field_validator('nama')
    @classmethod
    def validate_nama(cls, v):
        """Validasi nama hanya boleh huruf dan spasi"""
        if not re.match(r'^[a-zA-Z\s.\']+$', v):
            raise ValueError('Nama hanya boleh mengandung huruf, spasi, titik, dan tanda petik')
        return v.strip()
    
    @field_validator('nik')
    @classmethod
    def validate_nik(cls, v):
        """Validasi NIK harus 16 digit angka (jika diisi)"""
        if v is None or v == "":
            return v
        if not v.isdigit():
            raise ValueError('NIK harus berupa 16 digit angka')
        if len(v) != 16:
            raise ValueError('NIK harus 16 digit')
        return v

class PrestasiInput(BaseModel):
    nama_prestasi : str
    tingkat       : Optional[str] = None
    tahun         : Optional[str] = None

class PendaftarInput(BaseModel):
    siswa      : SiswaInput
    alamat     : AlamatInput
    orang_tua  : List[OrangTuaInput]
    wali       : Optional[WaliInput] = None
    prestasi   : Optional[List[PrestasiInput]] = []

class GeocodingRequest(BaseModel):
    alamat: str

# ══════════════════════════════════════════════════════════════
# Legacy schemas for existing endpoints
# ══════════════════════════════════════════════════════════════

class SiswaCreate(BaseModel):
    nisn: str
    nik: str
    nama_lengkap: str
    jenis_kelamin: str
    agama: str
    tempat_lahir: str
    tanggal_lahir: str
    alamat: str
    rt: str
    rw: str
    desa: str
    kecamatan: str
    kabupaten: str
    provinsi: str
    kode_pos: Optional[str] = None
    nama_ayah: str
    nik_ayah: Optional[str] = None
    tahun_lahir_ayah: Optional[str] = None
    pendidikan_ayah: Optional[str] = None
    pekerjaan_ayah: Optional[str] = None
    penghasilan_ayah: Optional[str] = None
    nama_ibu: str
    nik_ibu: Optional[str] = None
    tahun_lahir_ibu: Optional[str] = None
    pendidikan_ibu: Optional[str] = None
    pekerjaan_ibu: Optional[str] = None
    penghasilan_ibu: Optional[str] = None
    nama_wali: Optional[str] = None
    nik_wali: Optional[str] = None
    pendidikan_wali: Optional[str] = None
    pekerjaan_wali: Optional[str] = None
    penghasilan_wali: Optional[str] = None
    prestasi_json: Optional[str] = None

class SiswaUpdate(BaseModel):
    nama_lengkap: Optional[str] = None
    jenis_kelamin: Optional[str] = None
    agama: Optional[str] = None
    tempat_lahir: Optional[str] = None
    tanggal_lahir: Optional[str] = None
    alamat: Optional[str] = None
    rt: Optional[str] = None
    rw: Optional[str] = None
    desa: Optional[str] = None
    kecamatan: Optional[str] = None
    kabupaten: Optional[str] = None
    provinsi: Optional[str] = None
    kode_pos: Optional[str] = None
    nama_ayah: Optional[str] = None
    pekerjaan_ayah: Optional[str] = None
    nama_ibu: Optional[str] = None
    pekerjaan_ibu: Optional[str] = None

# Response models (untuk API response)
class SiswaResponse(BaseModel):
    id: int
    nisn: str
    nik: str
    nama_lengkap: str
    jenis_kelamin: str
    agama: str
    tempat_lahir: str
    tanggal_lahir: str
    alamat: str
    rt: str
    rw: str
    desa: str
    kecamatan: str
    kabupaten: str
    provinsi: str
    nama_ayah: str
    nama_ibu: str
    status: str
    catatan: Optional[str] = None
    tanggal_daftar: Optional[str] = None
    tanggal_verifikasi: Optional[str] = None

    class Config:
        from_attributes = True

class VerifyRequest(BaseModel):
    catatan: Optional[str] = None

class RejectRequest(BaseModel):
    catatan: str


# ══════════════════════════════════════════════════════════════
# NEW SCHEMAS FOR DATABASE V2 (with pendaftaran table)
# ══════════════════════════════════════════════════════════════

class KeluargaInput(BaseModel):
    hubungan: str  # "ayah", "ibu", "wali"
    nama: str = Field(..., min_length=3, max_length=100)
    nik: Optional[str] = None
    tahun_lahir: Optional[int] = None
    pendidikan: Optional[str] = None
    pekerjaan: Optional[str] = None
    penghasilan: Optional[float] = None
    no_hp: Optional[str] = None
    
    @field_validator('nama')
    @classmethod
    def validate_nama(cls, v):
        """Validasi nama hanya boleh huruf dan spasi"""
        if not re.match(r'^[a-zA-Z\s.\']+$', v):
            raise ValueError('Nama hanya boleh mengandung huruf, spasi, titik, dan tanda petik')
        return v.strip()
    
    @field_validator('nik')
    @classmethod
    def validate_nik(cls, v):
        """Validasi NIK harus 16 digit angka (jika diisi)"""
        if v is None or v == "":
            return v
        if not v.isdigit():
            raise ValueError('NIK harus berupa 16 digit angka')
        if len(v) != 16:
            raise ValueError('NIK harus 16 digit')
        return v

class PendaftaranInput(BaseModel):
    siswa: SiswaInput
    alamat: AlamatInput
    keluarga: List[KeluargaInput]  # List of ayah, ibu, wali
    prestasi: Optional[List[PrestasiInput]] = []
    tahun_ajaran: str = "2024/2025"  # Default tahun ajaran

class PendaftaranResponse(BaseModel):
    id_pendaftaran: int
    id_siswa: int
    nomor_pendaftaran: str
    tahun_ajaran: str
    status: str
    tanggal_daftar: str
    siswa: dict
    
    class Config:
        from_attributes = True

class SiswaDetailResponse(BaseModel):
    id: int
    nik: str
    nama_lengkap: str
    jenis_kelamin: str
    agama: str
    tempat_lahir: str
    tanggal_lahir: str
    created_at: str
    # Related data
    pendaftaran: Optional[dict] = None
    alamat: Optional[dict] = None
    keluarga: Optional[List[dict]] = []
    prestasi: Optional[List[dict]] = []
    
    class Config:
        from_attributes = True

class StatusUpdateRequest(BaseModel):
    status: str  # "pending", "verified", "rejected"
    catatan: Optional[str] = None

class CekHasilRequest(BaseModel):
    nik: str
    tanggal_lahir: str  # format: YYYY-MM-DD
    tahun_ajaran: Optional[str] = "2024/2025"
