from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import logging

from src.models.db_models import Base 

logger = logging.getLogger(__name__)

engine = None
SessionLocal = None

def init_db(db_url: str):
    global engine, SessionLocal
    if engine is None:
        try:
            engine = create_engine(db_url)
            
            Base.metadata.create_all(bind=engine)
            
            SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
            logger.info("Conexión a la base de datos establecida y modelos creados.")
        except Exception as e:
            logger.error(f"FATAL: No se pudo conectar a la base de datos o crear modelos: {e}")
            raise


def get_db_session_for_fastapi_dependency():

    if SessionLocal is None:
        logger.error("SessionLocal no inicializado. ¿Se llamó a init_db en main.py?")
        raise Exception("Database connection not initialized.")

    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()

get_db = get_db_session_for_fastapi_dependency