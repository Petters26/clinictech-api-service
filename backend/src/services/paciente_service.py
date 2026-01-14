from sqlalchemy.orm import Session
from src.repositories.paciente_repository import PacienteRepository
from src.models.schemas import PacienteCreate

class PacienteService:
    def __init__(self):
        self.repository = PacienteRepository()

    def listar_pacientes(self, db: Session):
        return self.repository.get_all(db)

    def crear_paciente(self, db: Session, paciente_data: PacienteCreate):
        return self.repository.create(db, paciente_data)