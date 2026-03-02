# app/schemas/product_schemas.py
from pydantic import BaseModel
from typing import List, Optional

# 1. Entrada: Para crear productos (POST /products/)
class ProductCreate(BaseModel):
    name: str
    description: str
    category: str

# 2. Salida: Para mostrar productos al cliente (GET /products/)
class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    category: str

    class Config:
        from_attributes = True # Clave para que funcione con SQLAlchemy

# 3. Búsqueda: El esquema que causaba el error 422
class ProductSearchQuery(BaseModel):
    query: str
    limit: int = 5

# 4. Respuesta RAG: Para el endpoint de búsqueda inteligente
class SearchResultResponse(BaseModel):
    query: str
    recommendation: str
    results: List[ProductResponse]