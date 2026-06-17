from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from sqlalchemy.ext.declarative import declarative_base

# Base untuk db_admin
BaseAdmin = declarative_base()

class AdminUser(BaseAdmin):
    __tablename__ = "admin_user"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    nama = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

# Keep User class for backward compatibility (alias to AdminUser)
User = AdminUser