from sqlalchemy.orm import Session
from src.repositories.doctor_repository import DoctorRepository

class DoctorService:
    def __init__(self):
        self.repository = DoctorRepository()

    def get_active_doctors(self, db: Session):
        return self.repository.get_all_active(db)