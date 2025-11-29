# API de Biblioteca

API REST para gestión de biblioteca con sistema de préstamos de libros, autenticación JWT y control de roles.

## Características

- 🔐 **Autenticación JWT**: Sistema seguro de tokens para proteger las rutas
- 👥 **Control de Roles**: Administradores y usuarios con permisos diferenciados
- 📚 **Gestión de Libros**: CRUD completo con control de stock
- 📖 **Sistema de Préstamos**: Gestión de préstamos con fechas y estados
- 🔒 **Rutas Protegidas**: Seguridad por token y rol

## Tecnologías

- **FastAPI**: Framework web moderno y rápido
- **Uvicorn**: Servidor ASGI de alto rendimiento
- **SQLAlchemy**: ORM para base de datos
- **JWT**: Autenticación con tokens
- **Pydantic**: Validación de datos
- **SQLite**: Base de datos (fácil cambiar a PostgreSQL/MySQL)

## Instalación

### 1. Crear entorno virtual

```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar variables de entorno

Copiar `.env.example` a `.env` y ajustar los valores:

```bash
cp .env.example .env
```

## Ejecutar la aplicación

```bash
cd back
uvicorn app.main:app --reload
```

La API estará disponible en: `http://localhost:8000`

## Documentación Interactiva

Una vez ejecutada la aplicación:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Estructura del Proyecto

```
back/
├── app/
│   ├── core/           # Configuración, base de datos, seguridad
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── security.py
│   │   └── dependencies.py
│   ├── models/         # Modelos de base de datos
│   │   ├── usuario.py
│   │   ├── libro.py
│   │   └── prestamo.py
│   ├── schemas/        # Schemas de validación (Pydantic)
│   │   ├── usuario.py
│   │   ├── libro.py
│   │   └── prestamo.py
│   ├── routes/         # Rutas/Endpoints
│   │   ├── auth.py
│   │   ├── libros.py
│   │   └── prestamos.py
│   └── main.py         # Punto de entrada
├── requirements.txt
├── .env
└── README.md
```

## Endpoints Principales

### Autenticación

| Método | Endpoint | Descripción | Autenticación |
|--------|----------|-------------|---------------|
| POST | `/auth/registro` | Registrar nuevo usuario | No |
| POST | `/auth/login` | Iniciar sesión | No |
| GET | `/auth/perfil` | Obtener perfil del usuario | Sí |

### Libros

| Método | Endpoint | Descripción | Rol Requerido |
|--------|----------|-------------|---------------|
| GET | `/libros/` | Listar libros | Usuario |
| GET | `/libros/{id}` | Obtener libro | Usuario |
| POST | `/libros/` | Crear libro | Admin |
| PUT | `/libros/{id}` | Actualizar libro | Admin |
| DELETE | `/libros/{id}` | Eliminar libro | Admin |

### Préstamos

| Método | Endpoint | Descripción | Rol Requerido |
|--------|----------|-------------|---------------|
| GET | `/prestamos/` | Listar préstamos | Usuario/Admin |
| GET | `/prestamos/{id}` | Obtener préstamo | Usuario/Admin |
| GET | `/prestamos/usuario/mis-prestamos` | Mis préstamos | Usuario |
| POST | `/prestamos/` | Crear préstamo | Admin |
| PUT | `/prestamos/{id}` | Actualizar préstamo | Admin |
| POST | `/prestamos/{id}/devolver` | Devolver libro | Admin |
| DELETE | `/prestamos/{id}` | Eliminar préstamo | Admin |

## Modelos de Datos

### Usuario
- `id`: ID único
- `email`: Email único
- `username`: Nombre de usuario único
- `nombre_completo`: Nombre completo
- `es_admin`: Booleano para rol de administrador
- `activo`: Estado del usuario

### Libro
- `id`: ID único
- `titulo`: Título del libro
- `autor`: Autor del libro
- `isbn`: ISBN único
- `editorial`: Editorial
- `anio_publicacion`: Año de publicación
- `descripcion`: Descripción
- `stock_total`: Stock total
- `stock_disponible`: Stock disponible para préstamo
- `activo`: Estado del libro

### Préstamo
- `id`: ID único
- `libro_id`: ID del libro prestado
- `usuario_id`: ID del usuario
- `fecha_prestamo`: Fecha del préstamo
- `fecha_devolucion_estimada`: Fecha estimada de devolución
- `fecha_devolucion_real`: Fecha real de devolución
- `estado`: Estado (prestado, devuelto, vencido)
- `observaciones`: Observaciones opcionales

## Uso de la API

### 1. Registrar un usuario administrador

```bash
curl -X POST "http://localhost:8000/auth/registro" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@biblioteca.com",
    "username": "admin",
    "nombre_completo": "Administrador",
    "password": "admin123",
    "es_admin": true
  }'
```

### 2. Iniciar sesión

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

Respuesta:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

### 3. Crear un libro (requiere token de admin)

```bash
curl -X POST "http://localhost:8000/libros/" \
  -H "Authorization: Bearer TU_TOKEN_AQUI" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Cien años de soledad",
    "autor": "Gabriel García Márquez",
    "isbn": "978-0307474728",
    "editorial": "Editorial Sudamericana",
    "anio_publicacion": 1967,
    "descripcion": "Una obra maestra de la literatura",
    "stock_total": 5,
    "stock_disponible": 5
  }'
```

### 4. Crear un préstamo (requiere token de admin)

```bash
curl -X POST "http://localhost:8000/prestamos/?usuario_id=1" \
  -H "Authorization: Bearer TU_TOKEN_AQUI" \
  -H "Content-Type: application/json" \
  -d '{
    "libro_id": 1,
    "fecha_devolucion_estimada": "2025-12-01T00:00:00",
    "observaciones": "Préstamo normal"
  }'
```

## Seguridad

- Las contraseñas se almacenan hasheadas con bcrypt
- Los tokens JWT expiran según la configuración (por defecto 30 minutos)
- Las rutas están protegidas por roles (admin/usuario)
- Solo los administradores pueden crear, actualizar y eliminar libros
- Solo los administradores pueden crear y gestionar préstamos
- Los usuarios pueden ver sus propios préstamos
- Los administradores pueden ver todos los préstamos

## Cambiar a PostgreSQL o MySQL

Para usar PostgreSQL o MySQL en lugar de SQLite, actualiza `DATABASE_URL` en `.env`:

### PostgreSQL:
```
DATABASE_URL=postgresql://usuario:password@localhost/biblioteca
```

### MySQL:
```
DATABASE_URL=mysql+pymysql://usuario:password@localhost/biblioteca
```

Y actualiza `requirements.txt` agregando el driver correspondiente:
- PostgreSQL: `psycopg2-binary`
- MySQL: `pymysql`

## Licencia

MIT License

