from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.core.database import Base

class Categoria(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    image_url = Column(String(255)) # Reemplaza imageRes (Int)
    background_color = Column(String(20)) # Ej: "#F8A44C"
    border_color = Column(String(20), nullable=True) # Ej: "#53B175"

    # Relación: Una categoría tiene muchos productos
    productos = relationship("Producto", back_populates="categoria")