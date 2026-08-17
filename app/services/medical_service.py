from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.core.security import create_access_token, hash_password, verify_password
from app.models.medical_staff import MedicalStaff
from app.schemas.medical import MedicalRegisterRequest, MedicalLoginRequest

def register_staff(db: Session, data: MedicalRegisterRequest):
    existing_staff = db.query(MedicalStaff).filter(MedicalStaff.username == data.username).first()
    if existing_staff:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Username already exists"
        )
    staff = MedicalStaff(
        username=data.username,
        hashed_password=hash_password(data.password),
        role=data.role
    )
    db.add(staff)
    db.commit()
    db.refresh(staff)
    return staff

def login_staff(db: Session, data: MedicalLoginRequest):
    staff = db.query(MedicalStaff).filter(MedicalStaff.username == data.username).first()
    if staff is None or not verify_password(data.password, staff.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Thông tin đăng nhập không chính xác"
        )
    return create_access_token(staff.username, staff.role)