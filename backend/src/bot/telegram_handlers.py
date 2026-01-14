import os
import logging
from telegram import Update
from telegram.ext import ContextTypes
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from datetime import datetime
from typing import Optional

from src.services.cita_service import CitaService
from src.models.schemas import SolicitudCitaInput

logger = logging.getLogger(__name__)


def get_db_session_for_handler() -> Optional[Session]:
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        logger.error("DATABASE_URL no encontrada en el entorno.")
        return None
    
    try:
        engine = create_engine(db_url)
        return Session(bind=engine)
    except Exception as e:
        logger.error(f"Fallo al crear sesión de DB para Handler: {e}")
        return None


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    
    user_name = update.effective_user.first_name
    
    welcome_message = (
        f"👋 ¡Hola {user_name}! Soy el Bot de Agendamiento de Citas de Clinictech.\n"
        "Puedo ayudarte a agendar citas con nuestros especialistas (Cardiología, Odontología, Medicina Interna).\n\n"
        "Dime, ¿en qué especialidad y para qué día aproximado deseas agendar tu cita? "
        "(Ejemplo: 'Quiero una cita de cardiología para el lunes.')"
    )
    
    await update.message.reply_text(welcome_message)


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    db_session = get_db_session_for_handler()
    
    if db_session is None:
        await update.message.reply_text("Error interno: No puedo conectar con la base de datos en este momento.")
        return

    try:
        telegram_user_id = str(update.effective_user.id)
        user_name = update.effective_user.first_name
        texto_paciente = update.message.text.strip()
        
        solicitud_input = SolicitudCitaInput(
            telegram_user_id=telegram_user_id,
            texto_paciente=texto_paciente
        )

        service = CitaService(db=db_session)
        cita_agendada = service.agendar_cita_inteligente(solicitud=solicitud_input, nombre_paciente=user_name)


        respuesta_exitosa = (
            "✅ ¡Cita Agendada con Éxito!\n\n"
            f"**Especialista:** Dr(a). {cita_agendada.medico_id} (ID)\n" 
            f"**Fecha y Hora:** {cita_agendada.fecha_hora.strftime('%d/%m/%Y a las %H:%M')}\n"
            f"**Motivo:** {cita_agendada.motivo[:30]}...\n"
            "Tu cita está *PENDIENTE* de confirmación final por parte de la clínica."
        )
        
        await update.message.reply_text(respuesta_exitosa)

    except ValueError as e:
        error_message = f"❌ Lo siento, no pude agendar tu cita. Razón: {e}"
        await update.message.reply_text(error_message)
    
    except Exception as e:
        logger.error(f"Error desconocido en message_handler: {e}")
        await update.message.reply_text("⚠️ Hubo un error inesperado al procesar tu solicitud. Inténtalo de nuevo más tarde.")
    
    finally:
        db_session.close()