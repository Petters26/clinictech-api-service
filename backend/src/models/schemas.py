from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
from src.models.db_models import CitaEstado


class DoctorBase(BaseModel):
    nombre: str
    especialidad_id: int 

class DoctorResponse(DoctorBase):
    id: int
    class Config:
        from_attributes = True


class PacienteBase(BaseModel):
    nombre: str
    telefono: Optional[str] = None
    cedula: Optional[str] = None
    telegram_user_id: Optional[str] = None

class PacienteResponse(PacienteBase):
    id: int
    class Config:
        from_attributes = True

class PacienteCreate(BaseModel):
    nombre: str
    telefono: str
    cedula: str
    telegram_user_id: str


class CitaCreate(BaseModel):
    paciente_id: int
    medico_id: int
    fecha_hora: datetime
    motivo: Optional[str] = None

class CitaResponse(BaseModel):
    id: int
    paciente_id: int
    medico_id: int 
    fecha_hora: datetime
    motivo: Optional[str] = None
    estado: str 
    
    class Config:
        from_attributes = True

class SolicitudCitaInput(BaseModel):
    telegram_user_id: str
    texto_paciente: str

class CitaUpdateStatus(BaseModel):
    estado: CitaEstado

class UsuarioCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None