from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product_schema import ProductCreate
from app.services.llm_service import LLMService

class ProductService:
    @staticmethod
    def create_product(db: Session, product_in: ProductCreate):
        # 1. Generamos el embedding de la descripción
        text_to_embed = f"{product_in.name}: {product_in.description}"
        embedding = LLMService.get_embedding(text_to_embed)

        # 2. Guardamos en la BD
        db_product = Product(
            name=product_in.name,
            description=product_in.description,
            category=product_in.category,
            embedding=embedding
        )
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def search_products(db: Session, query: str, limit: int = 5):
        """
        Busca productos usando similitud vectorial (coseno)
        """
        # 1. Obtenemos el vector de la consulta usando Gemini
        query_embedding = LLMService.get_embedding(query)
        
        # 2. Buscamos en la base de datos usando pgvector
        # Nota: .cosine_distance es el estándar para embeddings de texto
        products = db.query(Product).order_by(
            Product.embedding.cosine_distance(query_embedding)
        ).limit(limit).all()
        
        return products