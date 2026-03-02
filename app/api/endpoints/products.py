from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.product_schema import ProductCreate, ProductResponse, ProductSearchQuery, SearchResultResponse
from app.services.product_service import ProductService
from app.services.llm_service import LLMService

router = APIRouter()

@router.post("/", response_model=ProductResponse)
def create_product(product_in: ProductCreate, db: Session = Depends(get_db)):
    return ProductService.create_product(db, product_in)

@router.post("/search", response_model=SearchResultResponse) # <--- Usamos tu esquema aquí
def search_products(search_data: ProductSearchQuery, db: Session = Depends(get_db)):
    # 1. Usamos search_data.query y search_data.limit
    products_db = ProductService.search_products(db, search_data.query, limit=search_data.limit)
    
    # 2. Lógica de contexto y Gemini
    context = ". ".join([f"{p.name}: {p.description}" for p in products_db])
    ai_recommendation = LLMService.generate_answer(search_data.query, context)
    
    # 3. FastAPI se encargará de convertir products_db a ProductResponse automáticamente
    # gracias al response_model=SearchResultResponse y al from_attributes = True
    return {
        "query": search_data.query,
        "recommendation": ai_recommendation,
        "results": products_db
    }