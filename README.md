# ClinicTech - Sistema Integral de Gestión Médica & Bot de Agendamiento

**ClinicTech** es una solución full-stack diseñada para optimizar la interacción entre pacientes y servicios médicos. El sistema combina una plataforma administrativa web moderna con un **Bot de Telegram inteligente** que permite el agendamiento de citas mediante procesamiento de lenguaje natural y validación de datos en tiempo real.

## Arquitectura del Sistema

El proyecto utiliza una arquitectura de servicios desacoplados orquestados mediante **Docker**:

- **Backend:** FastAPI (Python 3.12+) con SQLAlchemy ORM. Implementa una arquitectura por capas (Services, Repositories, Models, API).
- **Frontend:** Vue.js 3 + Vite + Tailwind CSS. Interfaz administrativa de alta fidelidad con gestión de estado mediante Pinia.
- **Bot de Automatización:** Integración con la API de Telegram para agendamiento asíncrono.
- **Base de Datos:** PostgreSQL 16 para una persistencia de datos relacional robusta.

## Tecnologías Principales

| Capa         | Tecnologías                                                                 |
| :----------- | :-------------------------------------------------------------------------- |
| **Backend**  | FastAPI, SQLAlchemy, Alembic, Pydantic, Python-jose (JWT), Passlib (Bcrypt) |
| **Bot**      | Python-telegram-bot (v22.5), Threading                                      |
| **Frontend** | Vue 3, Pinia, Vue Router, Axios, Tailwind CSS, Lucide Icons                 |
| **DevOps**   | Docker, Docker Compose, PostgreSQL                                          |

## Estructura del Proyecto

```text
├── backend/               # Lógica de servidor y Bot
│   ├── src/
│   │   ├── api/           # Endpoints de FastAPI (Auth, Citas, Médicos, etc.)
│   │   ├── bot/           # Handlers del Bot de Telegram
│   │   ├── database/      # Configuración de conexión y modelos
│   │   ├── services/      # Lógica de negocio (Agendamiento inteligente)
│   │   └── seed.py        # Carga de datos iniciales
│   └── main.py            # Punto de entrada (FastAPI + Bot Thread)
├── frontend/              # Aplicación Web Administrativa
└── docker-compose.yml     # Orquestación de servicios
```

## Configuración e Instalación

### Requisitos Previos

- Docker y Docker Compose instalados.
- Un `TELEGRAM_TOKEN` (Obtenido mediante [@BotFather](https://t.me/botfather)).

### Despliegue Rápido (Recomendado)

1. **Clonar el repositorio:**

   ```bash
   git clone https://github.com/Petters26/clinictech-api-service.git
   cd clinictech-api-service

   ```

2. **Configurar variables de entorno**
   Crea un archivo `.env` en la raíz del proyecto basado en `.env.example`:

   ```env
   TELEGRAM_TOKEN=tu_token_aqui
   DATABASE_URL=postgresql://clinitech:pss123@db:5432/clinitech_db

   ```

3. **Levantar el stack tecnológico**
   Ejecuta el siguiente comando para construir e iniciar todos los contenedores:

   ```bash
   docker-compose up --build
   ```

> **Nota:** El sistema inicializará automáticamente la base de datos y cargará los **datos semilla** (Especialidades: Cardiología, Odontología, Medicina Interna).

- **Frontend:** [http://localhost:5173](http://localhost:5173)
- **API Docs (Swagger):** [http://localhost:8000/docs](http://localhost:8000/docs)

## El Bot de Agendamiento

El Bot permite a los pacientes registrados agendar citas simplemente escribiendo de forma natural.

- **Comandos:** `/start` para iniciar la interacción.
- **Lógica:** El bot captura el `telegram_user_id`, identifica al paciente en la DB y procesa el requerimiento a través del `CitaService`.

## Seguridad y Calidad

- **Autenticación:** Implementación de flujos OAuth2 con **Tokens JWT**.
- **Hashing:** Contraseñas protegidas con **Bcrypt**.
- **Integridad:** Validaciones estrictas de esquemas mediante **Pydantic**.
- **CORS:** Configurado para comunicación segura entre el frontend y backend.

## Autoría y Créditos

Proyecto desarrollado como parte de la formación en Ingeniería de Software.

- **Backend & Bot Architect:** [Petters26](https://github.com/Petters26)
- **Colaboradores:** Equipo de desarrollo ClinicTech (CtrlLuzzio, JStarWave84).
