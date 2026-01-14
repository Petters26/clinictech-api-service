from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from src.database.connection import get_db
from src.services.doctor_service import DoctorService
from src.models.schemas import DoctorResponse

router = APIRouter()
service = DoctorService()

@router.get("/", response_model=List[DoctorResponse])
async def list_doctors(db: Session = Depends(get_db)):
    return service.get_active_doctors(db)