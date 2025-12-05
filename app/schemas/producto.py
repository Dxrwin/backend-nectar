from pydantic import BaseModel
from typing import Optional, List

# Base común
class ProductoBase(BaseModel):
    name: str
    description: Optional[str] = ""
    quantity: str
    price: float
    image_url: str
    rating: Optional[float] = 0.0
    reviews: Optional[int] = 0
    categoria_id: int

# Para crear un producto (lo que envía el Admin)
class ProductoCreate(ProductoBase):
    pass

# Lo que recibe tu App Android (Response)
class ProductoResponse(ProductoBase):
    id: int
    # Este campo se calculará dinámicamente según el usuario
    is_favorite: bool = False 

    class Config:
        from_attributes = True