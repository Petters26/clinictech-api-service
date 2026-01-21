from sqlalchemy.orm import Session
from src.models.db_models import Paciente
from src.models.schemas import PacienteCreate

class PacienteRepository:
    def get_all(self, db: Session):
        return db.query(Paciente).all()

    def get_by_telegram_id(self, db: Session, telegram_id: str):
        return db.query(Paciente).filter(Paciente.telegram_user_id == telegram_id).first()

    def create(self, db: Session, paciente_data: PacienteCreate):
        db_paciente = Paciente(
            nombre=paciente_data.nombre,
            telefono=paciente_data.telefono,
            cedula=paciente_data.cedula,
            telegram_user_id=paciente_data.telegram_user_id
        )
        db.add(db_paciente)
        db.commit()
        db.refresh(db_paciente)
        return db_paciente