from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.medical import MedicalRegisterRequest, MedicalLoginRequest, TokenResponse
from app.services.medical_service import register_staff, login_staff

router = APIRouter(
    prefix="/api/v1/medical", 
    tags=["Medical Authentication"]
)

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(data: MedicalRegisterRequest, db: Session = Depends(get_db)):
    staff = register_staff(db, data)
    return {
        "message": "Đăng ký nhân viên y tế thành công",
        "data": {
            "id": staff.id, 
            "username": staff.username, 
            "role": staff.role
        }
    }

@router.post("/login", response_model=TokenResponse)
def login(data: MedicalLoginRequest, db: Session = Depends(get_db)):
    token = login_staff(db, data)
    return {
        "access_token": token, 
        "token_type": "bearer"
    }