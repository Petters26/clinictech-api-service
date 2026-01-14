"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from src.database.connection import Base
import enum

class EstadoCita(enum.Enum):
    PENDIENTE = "PENDIENTE"
    CONFIRMADA = "CONFIRMADA"
    CANCELADA = "CANCELADA"

class Cita(Base):
    __tablename__ = "citas"
    __table_args__ = {'extend_existing': True}

    id = Column(Integer, primary_key=True, index=True)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"))
    doctor_id = Column(Integer, ForeignKey("doctores.id"))
    fecha_hora = Column(DateTime, nullable=False)
    motivo = Column(String)
    estado = Column(Enum(EstadoCita), default=EstadoCita.PENDIENTE)

    """