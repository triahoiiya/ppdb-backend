"""
Database session untuk db_admin (admin user + konten website)
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Database URL untuk db_admin
DATABASE_URL_ADMIN = f"mysql+pymysql://{settings.DB_USER}:{settings.DB_PASS}@{settings.DB_HOST}:{settings.DB_PORT}/db_admin"

# Create engine untuk db_admin
engine_admin = create_engine(
    DATABASE_URL_ADMIN,
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=False
)

# Session factory
SessionLocalAdmin = sessionmaker(autocommit=False, autoflush=False, bind=engine_admin)

# Dependency untuk FastAPI
def get_db_admin():
    db = SessionLocalAdmin()
    try:
        yield db
    finally:
        db.close()
