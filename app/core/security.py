"""
Módulo de Seguridad
====================
Gestiona la autenticación y autorización de usuarios.

Conceptos clave para estudiantes:
- Hashing: Transformación irreversible de contraseñas
- JWT (JSON Web Token): Token seguro para autenticación sin estado
- Bcrypt: Algoritmo de hashing resistente a ataques de fuerza bruta
- Token Expiration: Los tokens tienen tiempo de vida limitado

Flujo de autenticación:
1. Usuario envía username + password
2. Sistema verifica password (verify_password)
3. Si es correcto, crea un JWT (create_access_token)
4. Usuario envía JWT en cada petición
5. Sistema verifica JWT (decode_access_token)
"""

from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.core.config import settings

# ============================================
# CONFIGURACIÓN DE ENCRIPTACIÓN
# ============================================

# CryptContext gestiona el hashing de contraseñas
# Bcrypt es un algoritmo diseñado específicamente para contraseñas:
# - Lento intencionalmente (dificulta ataques de fuerza bruta)
# - Usa "salt" automáticamente (evita rainbow tables)
# - deprecated="auto": Actualiza automáticamente hashes antiguos
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ============================================
# FUNCIONES DE CONTRASEÑAS
# ============================================

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verificar si una contraseña en texto plano coincide con su hash
    
    Esta función se usa durante el login para verificar que la
    contraseña ingresada sea correcta.
    
    Args:
        plain_password (str): Contraseña en texto plano (ej: "admin123")
        hashed_password (str): Contraseña hasheada de la BD
    
    Returns:
        bool: True si coinciden, False si no
    
    Ejemplo:
        # Durante el login
        es_valida = verify_password("admin123", usuario.hashed_password)
        if es_valida:
            # Crear token y permitir acceso
    
    Nota para estudiantes:
        NUNCA guardes contraseñas en texto plano en la base de datos.
        Siempre usa hashing. Si la BD es comprometida, las contraseñas
        hasheadas no pueden ser revertidas.
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Obtener el hash de una contraseña
    
    Esta función se usa durante el registro para guardar la contraseña
    de forma segura en la base de datos.
    
    Args:
        password (str): Contraseña en texto plano
    
    Returns:
        str: Hash de la contraseña (cadena larga y aleatoria)
    
    Ejemplo:
        # Durante el registro
        password_usuario = "MiPassword123"
        hash_seguro = get_password_hash(password_usuario)
        # Guardar hash_seguro en la BD, NO la contraseña original
    
    Características del hash:
        - Irreversible: No se puede obtener la contraseña original
        - Único: Cada contraseña genera un hash diferente
        - Determinístico: La misma contraseña siempre genera el mismo hash
    """
    return pwd_context.hash(password)


# ============================================
# FUNCIONES DE JWT (JSON Web Tokens)
# ============================================

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Crear un token JWT de acceso
    
    Un JWT es como un "pase de acceso" temporal que el cliente envía
    en cada petición para demostrar que está autenticado.
    
    Args:
        data (dict): Datos a incluir en el token (ej: {"sub": "admin", "es_admin": True})
        expires_delta (Optional[timedelta]): Tiempo de vida del token
    
    Returns:
        str: Token JWT firmado
    
    Ejemplo:
        # Crear token que expira en 30 minutos
        token = create_access_token(
            data={"sub": "admin", "es_admin": True},
            expires_delta=timedelta(minutes=30)
        )
    
    Estructura del JWT:
        El token tiene 3 partes separadas por puntos:
        1. Header: Tipo de token y algoritmo
        2. Payload: Datos del usuario (lo que pasamos en 'data')
        3. Signature: Firma para verificar autenticidad
        
        Ejemplo: eyJhbGc.eyJzdWI.SflKxwRJ
                 ^^^^^^^^ ^^^^^^^ ^^^^^^^^
                 Header   Payload Signature
    
    Nota de seguridad:
        - El token está firmado pero NO encriptado
        - No pongas información sensible en el token
        - Cualquiera puede leer el contenido, pero no puede modificarlo sin la SECRET_KEY
    """
    # Copiar los datos para no modificar el diccionario original
    to_encode = data.copy()
    
    # Calcular la fecha de expiración
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        # Si no se especifica, expira en 15 minutos
        expire = datetime.utcnow() + timedelta(minutes=15)
    
    # Agregar la fecha de expiración al payload
    # "exp" es un campo estándar de JWT que indica cuándo expira
    to_encode.update({"exp": expire})
    
    # Crear y firmar el token
    # La firma usa SECRET_KEY para garantizar que nadie pueda falsificar tokens
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> Optional[dict]:
    """
    Decodificar y validar un token JWT
    
    Esta función verifica que:
    1. El token sea válido (firma correcta)
    2. No haya expirado
    3. Tenga el formato correcto
    
    Args:
        token (str): Token JWT a verificar
    
    Returns:
        Optional[dict]: Datos del token si es válido, None si no lo es
    
    Ejemplo:
        # Verificar un token recibido del cliente
        payload = decode_access_token(token)
        if payload:
            username = payload.get("sub")
            print(f"Usuario autenticado: {username}")
        else:
            print("Token inválido o expirado")
    
    Casos de error:
        - Token expirado: JWTError
        - Token con firma inválida: JWTError
        - Token con formato incorrecto: JWTError
    
    Nota para estudiantes:
        Esta función es crucial para la seguridad. Si retorna None,
        el usuario NO está autenticado y debe ser rechazado.
    """
    try:
        # Intentar decodificar el token
        # jwt.decode verifica automáticamente:
        # - La firma (usando SECRET_KEY)
        # - La fecha de expiración
        # - El formato del token
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        # Si hay cualquier error (expirado, firma inválida, etc.)
        # retornar None para indicar que el token no es válido
        return None

