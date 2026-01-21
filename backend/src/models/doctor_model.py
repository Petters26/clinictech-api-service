"""
from sqlalchemy import Column, Integer, String, Boolean
from src.database.connection import Base

class Doctor(Base):
    __tablename__ = "doctores"
    __table_args__ = {'extend_existing': True}

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    especialidad = Column(String, nullable=False)
    esta_activo = Column(Boolean, default=True)
    """