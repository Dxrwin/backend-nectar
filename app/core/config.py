"""
Configuración de la Aplicación
================================
Este módulo gestiona todas las variables de configuración de la aplicación.
Las variables se cargan desde el archivo .env para mayor seguridad.

Conceptos clave para estudiantes:
- Pydantic Settings: Valida y carga variables de entorno automáticamente
- Variables de entorno: Permiten configurar la app sin cambiar el código
- Seguridad: Las credenciales nunca se suben a Git (están en .env)
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Clase de configuración de la aplicación
    
    Esta clase define todas las variables de configuración necesarias.
    Pydantic valida automáticamente que las variables existan y tengan
    el tipo correcto.
    
    Atributos:
        SECRET_KEY (str): Clave secreta para firmar tokens JWT
                          Debe ser una cadena aleatoria y segura
        ALGORITHM (str): Algoritmo de encriptación para JWT (por defecto HS256)
        ACCESS_TOKEN_EXPIRE_MINUTES (int): Tiempo de expiración del token en minutos
        DATABASE_URL (str): URL de conexión a la base de datos
                           Formato: mysql+pymysql://usuario:password@host:puerto/db
    
    Ejemplo de uso:
        from app.core.config import settings
        print(settings.DATABASE_URL)
    """
    
    # Clave secreta para JWT - NUNCA compartir en producción
    SECRET_KEY: str = ""
    
    # Algoritmo de encriptación (HS256 es el estándar para JWT)
    ALGORITHM: str = "HS256"
    
    # Tiempo de vida del token (30 minutos por defecto)
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # URL de conexión a la base de datos
    DATABASE_URL: Optional[str] = None
    
    class Config:
        """
        Configuración de Pydantic
        
        env_file: Le dice a Pydantic que busque las variables en el archivo .env
        """
        env_file = ".env"


# Instancia global de configuración
# Se carga automáticamente al importar este módulo
settings = Settings()
