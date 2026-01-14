"""
from sqlalchemy import Column, Integer, String
from src.database.connection import Base

class Paciente(Base):
    __tablename__ = "pacientes"
    __table_args__ = {'extend_existing': True}

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    telefono = Column(String, nullable=True)
    telegram_user_id = Column(String, unique=True, index=True, nullable=False)
    """