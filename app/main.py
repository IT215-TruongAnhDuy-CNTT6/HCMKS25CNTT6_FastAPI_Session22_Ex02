from fastapi import FastAPI
from app.db.database import Base, engine
from app.routers.medical import router as medical_router
from app.routers.prescriptions import router as prescription_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MedCare Authentication API")
app.include_router(medical_router)
app.include_router(prescription_router)

@app.get("/")
def root():
    return {
        "message": "Server đang khởi chạy"
    }