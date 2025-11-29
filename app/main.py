from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base
from app.routes import auth, libros, prestamos

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

# Crear la aplicación FastAPI
app = FastAPI(
    title="API",
    description="API para gestión de con préstamos",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar los orígenes permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir las rutas
app.include_router(auth.router)


@app.get("/", tags=["Root"])
async def root():
    """
    Endpoint raíz
    """
    return {
        "mensaje": "API de Biblioteca",
        "version": "1.0.0",
        "documentacion": "/docs"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """
    Verificar el estado de la API
    """
    return {
        "status": "ok",
        "message": "API funcionando correctamente"
    }

