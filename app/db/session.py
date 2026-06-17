"""
app/db/session.py — Koneksi ke MySQL via SQLAlchemy
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# ── Konfigurasi koneksi db_ppdb (untuk data siswa) ────────────
DB_USER     = os.getenv("DB_USER",     "root")
DB_PASSWORD = os.getenv("DB_PASS", "Admin123!")
DB_HOST     = os.getenv("DB_HOST",     "localhost")
DB_PORT     = os.getenv("DB_PORT",     "3307")
DB_NAME     = os.getenv("DB_NAME",     "db_ppdb")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine       = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ── Konfigurasi koneksi db_admin (untuk login admin) ──────────
DB_ADMIN_NAME = os.getenv("DB_ADMIN_NAME", "db_admin")
DATABASE_ADMIN_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_ADMIN_NAME}"

engine_admin = create_engine(DATABASE_ADMIN_URL, echo=False)
SessionAdmin = sessionmaker(autocommit=False, autoflush=False, bind=engine_admin)

def get_db():
    """Dependency untuk mendapatkan database session (db_ppdb)"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_db_admin():
    """Dependency untuk mendapatkan database session (db_admin)"""
    db = SessionAdmin()
    try:
        yield db
    finally:
        db.close()
