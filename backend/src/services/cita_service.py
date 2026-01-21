from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional
import random
import logging
from src.models.db_models import Cita, CitaEstado
from src.models.schemas import SolicitudCitaInput, CitaResponse, CitaCreate
from src.repositories.cita_repository import CitaRepository

class IAResult:
    def __init__(self, especialidad: str, fecha_preferida: Optional[datetime] = None, intencion: str = "AGENDAR"):
        self.especialidad = especialidad
        self.fecha_preferida = fecha_preferida
        self.intencion = intencion

def simular_analisis_ia(texto_paciente: str) -> IAResult:
    texto_lower = texto_paciente.lower()
    if "cardio" in texto_lower:
        especialidad = "Cardiología"
    elif "psico" in texto_lower:
        especialidad = "Psicología"
    elif "interna" in texto_lower or "medicina" in texto_lower:
        especialidad = "Medicina Interna"
    else:
        especialidad = "Cardiología"
    return IAResult(especialidad=especialidad)

class CitaService:
    def __init__(self, db: Session):
        self.repository = CitaRepository(db)

    def agendar_cita_manual(self, cita_data: CitaCreate) -> Cita:
        conflicto = self.repository.get_cita_conflicto(cita_data.medico_id, cita_data.fecha_hora)
        if conflicto:
            raise ValueError("El médico ya tiene una cita en ese horario.")
        return self.repository.create_cita(
            paciente_id=cita_data.paciente_id,
            medico_id=cita_data.medico_id,
            fecha_hora=cita_data.fecha_hora,
            motivo=cita_data.motivo
        )

    def agendar_cita_inteligente(self, solicitud: SolicitudCitaInput, nombre_paciente: str) -> CitaResponse:
        ia_resultado = simular_analisis_ia(solicitud.texto_paciente)
        paciente = self.repository.create_or_get_paciente(
            nombre=nombre_paciente, 
            telefono="0000000000",
            telegram_user_id=solicitud.telegram_user_id
        )
        medicos_en_esp = self.repository.get_medico_by_especialidad(ia_resultado.especialidad)
        if not medicos_en_esp:
            raise ValueError(f"No hay médicos en {ia_resultado.especialidad}")

        fecha_cita_base = datetime.now().date() + timedelta(days=1) 
        horas_preferidas = [10, 14, 16] 
        for hora in horas_preferidas:
            fecha_hora_propuesta = datetime.combine(fecha_cita_base, datetime.min.time().replace(hour=hora))
            medico_disponible = random.choice(medicos_en_esp)
            conflicto = self.repository.get_cita_conflicto(medico_disponible.id, fecha_hora_propuesta)
            if not conflicto:
                cita = self.repository.create_cita(
                    paciente_id=paciente.id,
                    medico_id=medico_disponible.id,
                    fecha_hora=fecha_hora_propuesta,
                    motivo=solicitud.texto_paciente
                )
                return CitaResponse.model_validate(cita)
        raise ValueError("No hay horarios disponibles.")

    def obtener_historial_paciente(self, paciente_id: int):
        return self.repository.get_by_paciente(paciente_id)
    
    def cambiar_estado(self, cita_id: int, nuevo_estado: CitaEstado) -> CitaResponse:
        cita_actualizada = self.repository.update_status(cita_id, nuevo_estado)
        if not cita_actualizada:
            raise ValueError(f"No se encontró ninguna cita con el ID {cita_id}")
        return CitaResponse.model_validate(cita_actualizada)