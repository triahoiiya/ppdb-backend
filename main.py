from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.db.session import engine
from app.api.router import api_router
import os

app = FastAPI(
    title="PPDB API",
    description="API untuk Sistem PPDB Online",
    version="1.0.0"
)

# CORS configuration - MUST be before any routes
origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:3000",
    # Add more origins for production if needed
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Static files untuk upload gambar
os.makedirs("static/uploads", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# API routes
app.include_router(api_router, prefix="/api")

@app.on_event("startup")
def startup():
    try:
        from app.db.models.user_model import User
        from app.db.models.siswa_model import Siswa
        from app.db.models.pengumuman_model import Pengumuman
        conn = engine.connect()
        print("✅ Koneksi MySQL berhasil!")
        conn.close()
    except Exception as e:
        print(f"❌ Koneksi gagal: {e}")

@app.get("/")
def root():
    return {"message": "PPDB API is running", "docs": "/docs", "version": "1.0.0"}
