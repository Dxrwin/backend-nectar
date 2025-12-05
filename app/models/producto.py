from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.core.database import Base

class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), index=True, nullable=False)
    description = Column(String(500), default="")
    quantity = Column(String(50), default="1kg") # Ej: "1kg, Price"
    price = Column(Float, nullable=False) # Guardamos como número para cálculos
    image_url = Column(String(255)) # Reemplaza imageRes
    rating = Column(Float, default=0.0)
    reviews = Column(Integer, default=0)
    
    # Clave foránea para relacionar con Categoría
    # Nota: Tu modelo Kotlin tiene 'category: String', pero en backend
    # es mejor relacionarlo por ID.
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    
    categoria = relationship("Categoria", back_populates="productos")
    favoritos = relationship("Favorito", back_populates="producto")