from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models.user_model import User

class AuthRepository:

    @staticmethod
    def get_user(email=None, username=None):
        db: Session = SessionLocal()
        try:
            if email:
                return db.query(User).filter(User.email == email).first()
            if username:
                return db.query(User).filter(User.username == username).first()
        finally:
            db.close()

    @staticmethod
    def create_user(email, username, password, role="user"):
        db: Session = SessionLocal()
        try:
            user = User(
                email=email,
                username=username,
                password=password,
                role=role
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        finally:
            db.close()