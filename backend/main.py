import threading
import logging
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.auth_routes import router as auth_router
from src.api.admin_routes import router as admin_router 
from src.api.doctor_routes import router as doctor_router
from src.api.paciente_routes import router as paciente_router
from src.api.cita_routes import router as cita_router

from telegram.ext import Application, CommandHandler, MessageHandler, filters
from src.bot.telegram_handlers import start_command, message_handler 
from src.database.connection import init_db
from src.seed import seed_data 

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

DATABASE_URL = os.getenv("DATABASE_URL") 

@asynccontextmanager
async def lifespan(app: FastAPI):
    if DATABASE_URL:
        init_db(DATABASE_URL)
        seed_data()
    
    bot_thread = threading.Thread(target=run_telegram_bot, daemon=True)
    bot_thread.start()
    
    yield 

app = FastAPI(lifespan=lifespan, title="Clinictech Agendamiento API")

origins = [
    "http://localhost:5173",    
    "http://127.0.0.1:5173",    
    "http://0.0.0.0:5173"       
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(admin_router, prefix="/api/v1/admin", tags=["Admin"]) 
app.include_router(doctor_router, prefix="/api/v1/doctors", tags=["Doctors"])
app.include_router(paciente_router, prefix="/api/v1/patients", tags=["Patients"])
app.include_router(cita_router, prefix="/api/v1/appointments", tags=["Appointments"])
app.include_router(auth_router,XHprefix="/api/v1/auth", tags=["Auth"])

def run_telegram_bot():
    token = os.getenv("TELEGRAM_TOKEN") 
    if not token:
        logger.error("No se encontró TELEGRAM_TOKEN")
        return
        
    try:
        application = Application.builder().token(token).build()
        application.add_handler(CommandHandler("start", start_command))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
        
        logger.info("Telegram Bot corriendo...")
        
        application.run_polling(
            poll_interval=1, 
            close_loop=False, 
            stop_signals=None
        ) 
    except Exception as e:
        logger.error(f"Error al iniciar el Bot de Telegram: {e}")