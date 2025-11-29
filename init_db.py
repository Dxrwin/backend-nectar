"""
Script para inicializar la base de datos con un usuario administrador por defecto
"""
from app.core.database import SessionLocal, engine, Base
from app.models.usuario import Usuario
from app.core.security import get_password_hash


def init_db():
    """Inicializar la base de datos"""
    print("Creando tablas...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Verificar si ya existe un usuario admin
        admin_existente = db.query(Usuario).filter(
            Usuario.username == "admin"
        ).first()
        
        if not admin_existente:
            print("Creando usuario administrador por defecto...")
            password = "admin123"
            # Asegurar que la contraseña no exceda 72 bytes para bcrypt
            if len(password.encode('utf-8')) > 72:
                password = password[:72]
            admin = Usuario(
                email="admin@biblioteca.com",
                username="admin",
                nombre_completo="Administrador",
                hashed_password=get_password_hash(password),
                es_admin=True,
                activo=True
            )
            db.add(admin)
            db.commit()
            print("✓ Usuario administrador creado exitosamente")
            print("  Username: admin")
            print("  Password: admin123")
            print("  Email: admin@biblioteca.com")
        else:
            print("✓ Usuario administrador ya existe")
        
        print("\n✓ Base de datos inicializada correctamente")
        
    except Exception as e:
        print(f"✗ Error al inicializar la base de datos: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_db()

