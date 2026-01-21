from sqlalchemy.orm import Session
from datetime import datetime
from src.models.db_models import Cita, CitaEstado, Paciente, Medico, Especialidad

class CitaRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_or_get_paciente(self, nombre: str, telefono: str, telegram_user_id: str) -> Paciente:
        paciente = self.db.query(Paciente).filter(Paciente.telegram_user_id == telegram_user_id).first()
        if not paciente:
            paciente = Paciente(
                nombre=nombre,
                telefono=telefono,
                telegram_user_id=telegram_user_id
            )
            self.db.add(paciente)
            self.db.commit()
            self.db.refresh(paciente)
        return paciente

    def get_medico_by_especialidad(self, nombre_especialidad: str):
        return self.db.query(Medico).join(Especialidad).filter(Especialidad.nombre == nombre_especialidad).all()

    def get_cita_conflicto(self, medico_id: int, fecha_hora: datetime) -> Cita:
        return self.db.query(Cita).filter(
            Cita.medico_id == medico_id,
            Cita.fecha_hora == fecha_hora,
            Cita.estado.in_([CitaEstado.PENDIENTE, CitaEstado.CONFIRMADA])
        ).first()
    
    def create_cita(self, paciente_id: int, medico_id: int, fecha_hora: datetime, motivo: str) -> Cita:
        nueva_cita = Cita(
            paciente_id=paciente_id,
            medico_id=medico_id,
            fecha_hora=fecha_hora,
            motivo=motivo,
            estado=CitaEstado.PENDIENTE
        )
        self.db.add(nueva_cita)
        self.db.commit()
        self.db.refresh(nueva_cita)
        return nueva_cita

    def get_by_paciente(self, paciente_id: int):
        return self.db.query(Cita).filter(Cita.paciente_id == paciente_id).all()
    
    def update_status(self, cita_id: int, nuevo_estado: CitaEstado) -> Cita:
        cita = self.db.query(Cita).filter(Cita.id == cita_id).first()
        if cita:
            cita.estado = nuevo_estado
            self.db.commit()
            self.db.refresh(cita)
        return cita