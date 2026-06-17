from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db_admin
from . import schema, service

router = APIRouter()

@router.post("/login", response_model=schema.TokenResponse)
def login(request: schema.LoginRequest, db: Session = Depends(get_db_admin)):
    """Login endpoint"""
    user = service.authenticate_user(db, request.username, request.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username atau password salah",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token
    access_token = service.create_access_token(
        data={"sub": user.username, "role": "admin"}
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": None,  # admin_user doesn't have email field
            "role": "admin"
        }
    }

@router.get("/me", response_model=schema.UserResponse)
def get_current_user(username: str, db: Session = Depends(get_db_admin)):
    """Get current user info"""
    user = service.get_user_by_username(db, username)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "id": user.id,
        "username": user.username,
        "email": None,
        "role": "admin"
    }
