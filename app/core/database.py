"""
Configuración de Base de Datos
================================
Este módulo configura la conexión a la base de datos usando SQLAlchemy.

Conceptos clave para estudiantes:
- ORM (Object-Relational Mapping): Trabajar con objetos en lugar de SQL directo
- SQLAlchemy: ORM más popular de Python
- Session: Gestiona las transacciones con la base de datos
- Connection Pool: Reutiliza conexiones para mejor rendimiento

Arquitectura:
1. Engine: Motor de conexión a la BD
2. SessionLocal: Fábrica de sesiones
3. Base: Clase base para todos los modelos
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# ============================================
# CONFIGURACIÓN DE CONEXIÓN
# ============================================

# Configurar argumentos según el tipo de base de datos
# SQLite requiere check_same_thread=False para usar con FastAPI
connect_args = {}
if settings.DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

# ============================================
# MOTOR DE BASE DE DATOS
# ============================================

# Crear el motor de base de datos
# El motor es responsable de gestionar las conexiones físicas a la BD
engine = create_engine(
    settings.DATABASE_URL,
    connect_args=connect_args,
    pool_pre_ping=True,  # Verificar que la conexión esté viva antes de usarla
    echo=False  # Cambiar a True para debug (muestra las queries SQL)
)

# ============================================
# FÁBRICA DE SESIONES
# ============================================

# SessionLocal es una "fábrica" que crea sesiones de base de datos
# Cada sesión representa una "conversación" con la base de datos
# autocommit=False: Las transacciones deben confirmarse manualmente
# autoflush=False: No envía cambios automáticamente a la BD
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ============================================
# CLASE BASE PARA MODELOS
# ============================================

# Base es la clase padre de todos nuestros modelos
# Hereda funcionalidad de SQLAlchemy para mapear clases a tablas
Base = declarative_base()


# ============================================
# DEPENDENCIA DE BASE DE DATOS
# ============================================

def get_db():
    """
    Dependencia para obtener la sesión de base de datos
    
    Esta función es una "dependencia" de FastAPI que proporciona
    una sesión de base de datos a nuestros endpoints.
    
    Funcionamiento:
    1. Crea una nueva sesión
    2. La "entrega" (yield) al endpoint que la solicite
    3. Garantiza que se cierre después de usarla (finally)
    
    Uso en endpoints:
        @app.get("/libros/")
        def listar_libros(db: Session = Depends(get_db)):
            # Aquí db es una sesión lista para usar
            libros = db.query(Libro).all()
            return libros
    
    Yields:
        Session: Sesión de base de datos activa
    
    Nota para estudiantes:
        El patrón "yield" asegura que la sesión siempre se cierre,
        incluso si hay un error. Es similar a un try-finally automático.
    """
    db = SessionLocal()
    try:
        # Entregar la sesión al código que la solicite
        yield db
    finally:
        # Asegurar que la sesión se cierre después de usarla
        # Esto libera recursos y evita fugas de memoria
        db.close()

