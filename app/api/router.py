from fastapi import APIRouter
from app.modules.auth.routes import router as auth_router
from app.modules.siswa.routes import router as siswa_router
from app.modules.siswa.routes_v2 import router as siswa_router_v2
from app.modules.pengumuman.routes import router as pengumuman_router
from app.modules.konten.routes import router as konten_router
from app.modules.rekap.routes import router as rekap_router
from app.modules.jadwal.routes import router as jadwal_router
from app.modules.pesan.routes import router as pesan_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["Auth"])
api_router.include_router(siswa_router, prefix="/siswa/v1", tags=["Siswa V1 (Legacy)"])
api_router.include_router(siswa_router_v2, prefix="/siswa", tags=["Siswa V2"])
api_router.include_router(pengumuman_router, prefix="/pengumuman", tags=["Pengumuman"])
api_router.include_router(konten_router, prefix="/konten", tags=["Konten Sekolah"])
api_router.include_router(rekap_router, prefix="/rekap", tags=["Rekap & Export"])
api_router.include_router(jadwal_router, prefix="/jadwal", tags=["Jadwal PPDB"])
api_router.include_router(pesan_router, prefix="/pesan", tags=["Pesan Kontak"])