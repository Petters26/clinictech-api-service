from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from src.database.connection import get_db
from src.services.paciente_service import PacienteService
from src.models.schemas import PacienteResponse, PacienteCreate

router = APIRouter()
service = PacienteService()

@router.get("/", response_model=List[PacienteResponse])
async def list_patients(db: Session = Depends(get_db)):
    return service.listar_pacientes(db)

@router.post("/", response_model=PacienteResponse)
async def create_patient(paciente: PacienteCreate, db: Session = Depends(get_db)):
    return service.crear_paciente(db, paciente)