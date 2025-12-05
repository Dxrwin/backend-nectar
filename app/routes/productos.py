from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.core.dependencies import get_current_user, require_admin
from app.models.producto import Producto
from app.models.favorito import Favorito
from app.models.usuario import Usuario
from app.schemas.producto import ProductoResponse, ProductoCreate

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.get("/", response_model=List[ProductoResponse])
async def listar_productos(
    categoria_id: Optional[int] = None,
    buscar: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_user) # Necesitamos el usuario para saber si es favorito
):
    """Obtiene productos con filtros y estado de favorito"""
    query = db.query(Producto)
    
    if categoria_id:
        query = query.filter(Producto.categoria_id == categoria_id)
    
    if buscar:
        query = query.filter(Producto.name.ilike(f"%{buscar}%"))
        
    productos = query.all()
    
    # Lógica para mapear is_favorite dinámicamente
    # Obtenemos los IDs de los productos favoritos de este usuario
    fav_ids = [f.producto_id for f in db.query(Favorito).filter(Favorito.usuario_id == current_user.id).all()]
    
    # Añadimos el campo is_favorite manualmente a la respuesta
    resultado = []
    for p in productos:
        p_dict = p.__dict__
        p_dict['is_favorite'] = p.id in fav_ids
        resultado.append(p_dict)
        
    return resultado

@router.post("/", response_model=ProductoResponse)
async def crear_producto(
    producto: ProductoCreate,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(require_admin) # Solo admin crea productos
):
    nuevo_producto = Producto(**producto.model_dump())
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    return nuevo_producto