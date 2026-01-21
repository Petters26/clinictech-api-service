from sqlalchemy.orm import Session
from src.models.db_models import Medico

class DoctorRepository:
    def get_all_active(self, db: Session):
        return db.query(Medico).all()