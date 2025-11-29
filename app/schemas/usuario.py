from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class UsuarioBase(BaseModel):
    """Schema base de Usuario"""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    nombre_completo: str = Field(..., min_length=1, max_length=100)


class UsuarioCreate(UsuarioBase):
    """Schema para crear usuario"""
    password: str = Field(..., min_length=6, max_length=100)
    es_admin: bool = False


class UsuarioResponse(UsuarioBase):
    """Schema de respuesta de Usuario"""
    id: int
    es_admin: bool
    activo: bool
    
    class Config:
        from_attributes = True


class UsuarioLogin(BaseModel):
    """Schema para login"""
    username: str
    password: str


class Token(BaseModel):
    """Schema para token de acceso"""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Schema de datos del token"""
    username: Optional[str] = None
    es_admin: bool = False

