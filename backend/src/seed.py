from sqlalchemy.orm import Session
from sqlalchemy import create_engine
import os
import logging
from src.models.db_models import Especialidad, Medico, Paciente, Base

logger = logging.getLogger(__name__)

def get_db_session(db_url):
    try:
        engine = create_engine(db_url)
        SessionLocal = Session(bind=engine)
        return SessionLocal
    except Exception as e:
        logger.error(f"Error al conectar la DB en seed.py: {e}")
        return None

def seed_data():
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        return
    db: Session = get_db_session(db_url)
    if db is None:
        return
    try:

        especialidades_data = ['Cardiología', 'Odontología', 'Medicina Interna']
        for nombre_esp in especialidades_data:
            if not db.query(Especialidad).filter(Especialidad.nombre == nombre_esp).first():
                db.add(Especialidad(nombre=nombre_esp))
        db.commit()

        cardio = db.query(Especialidad).filter(Especialidad.nombre == 'Cardiología').first()
        odonto = db.query(Especialidad).filter(Especialidad.nombre == 'Odontología').first()
        interna = db.query(Especialidad).filter(Especialidad.nombre == 'Medicina Interna').first()


        medicos_data = [
            {'nombre': 'Alejandro Ruiz', 'esp_id': cardio.id},
            {'nombre': 'Carolina Diaz', 'esp_id': odonto.id},
            {'nombre': 'Daniel Gomez', 'esp_id': interna.id},
        ]

        for data in medicos_data:
            if not db.query(Medico).filter(Medico.nombre == data['nombre']).first():
                db.add(Medico(nombre=data['nombre'], especialidad_id=data['esp_id']))
        

        pacientes_data = [
            {'nombre': 'Pedro Rivero', 'tel': '123456789', 'ced': 'V1234567', 'tg_id': '11223344'},
            {'nombre': 'Juan Perez', 'tel': '987654321', 'ced': 'V7654321', 'tg_id': '55667788'}
        ]

        for p_data in pacientes_data:
            if not db.query(Paciente).filter(Paciente.cedula == p_data['ced']).first():
                db.add(Paciente(
                    nombre=p_data['nombre'], 
                    telefono=p_data['tel'], 
                    cedula=p_data['ced'], 
                    telegram_user_id=p_data['tg_id']
                ))

        db.commit()
        logger.info("Datos semilla (Médicos y Pacientes) cargados exitosamente.")
    except Exception as e:
        db.rollback()
        logger.error(f"Error al cargar datos semilla: {e}")
    finally:
        db.close()