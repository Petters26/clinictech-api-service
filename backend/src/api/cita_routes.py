from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from src.services.cita_service import CitaService
from src.database.connection import get_db
from src.models.schemas import CitaCreate, CitaResponse

router = APIRouter()

@router.post("/", response_model=CitaResponse)
def crear_cita(cita: CitaCreate, db: Session = Depends(get_db)):
    try:
        service = CitaService(db)
        return service.agendar_cita_manual(cita)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        print(f"Error fatal: {e}")
        raise HTTPException(status_code=500, detail="Error interno del servidor")

@router.get("/{paciente_id}", response_model=List[CitaResponse])
def obtener_citas_paciente(paciente_id: int, db: Session = Depends(get_db)):
    service = CitaService(db)
    return service.obtener_historial_paciente(paciente_id)