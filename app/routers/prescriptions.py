from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.core.security import decode_access_token

router = APIRouter(
    prefix="/api/v1/prescriptions", 
    tags=["Prescriptions"]
)
bearer = HTTPBearer()

def get_current_staff(credentials: HTTPAuthorizationCredentials = Depends(bearer)):
    try:
        return decode_access_token(credentials.credentials)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail=str(e), 
            headers={"WWW-Authenticate": "Bearer"}
        )

@router.post("")
def create_prescription(payload: dict = Depends(get_current_staff)):
    if payload.get("role") != "doctor":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Không đủ quyền hạn"
        )
    return {
        "message": "Tạo đơn thuốc thành công", 
        "created_by": payload.get("sub")
    }

@router.get("/view")
def view_prescriptions(payload: dict = Depends(get_current_staff)):
    if payload.get("role") not in {"doctor", "pharmacist"}:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Không đủ quyền hạn"
        )
    return {
        "message": "Xem đơn thuốc thành công", 
        "user": payload.get("sub"), 
        "role": payload.get("role")
    }