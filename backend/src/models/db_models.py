from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship, DeclarativeBase
import enum

class Base(DeclarativeBase):
    pass

class CitaEstado(enum.Enum):
    PENDIENTE = "PENDIENTE"
    CONFIRMADA = "CONFIRMADA"
    CANCELADA = "CANCELADA"
    FINALIZADA = "FINALIZADA"

class Especialidad(Base):
    __tablename__ = 'especialidades'
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True, nullable=False)
    medicos = relationship("Medico", back_populates="especialidad")

class Medico(Base):
    __tablename__ = 'medicos'
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    especialidad_id = Column(Integer, ForeignKey('especialidades.id'), nullable=False)
    especialidad = relationship("Especialidad", back_populates="medicos")
    citas = relationship("Cita", back_populates="medico")

class Paciente(Base):
    __tablename__ = 'pacientes'
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    telefono = Column(String, unique=True, index=True)
    cedula = Column(String, unique=True, index=True)
    telegram_user_id = Column(String, unique=True, index=True, nullable=True) 
    citas = relationship("Cita", back_populates="paciente")

class Cita(Base):
    __tablename__ = 'citas'
    id = Column(Integer, primary_key=True, index=True)
    paciente_id = Column(Integer, ForeignKey('pacientes.id'), nullable=False)
    medico_id = Column(Integer, ForeignKey('medicos.id'), nullable=False)
    fecha_hora = Column(DateTime, index=True, nullable=False)
    estado = Column(Enum(CitaEstado), default=CitaEstado.PENDIENTE, nullable=False)
    motivo = Column(String, nullable=True)
    paciente = relationship("Paciente", back_populates="citas")
    medico = relationship("Medico", back_populates="citas")

class Usuario(Base):
    __tablename__ = 'usuarios'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    rol = Column(String, default="admin")