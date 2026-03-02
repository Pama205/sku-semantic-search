from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # 1. Importar CORSMiddleware
from sqlalchemy import text
from app.core.config import settings
from app.api.endpoints import auth, products
from app.db.session import engine, Base

def create_tables():
    with engine.connect() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        conn.commit()
    Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

# 2. Configurar CORS ANTES de las rutas
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"], # El puerto por defecto de Angular
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

create_tables()

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(products.router, prefix="/products", tags=["Products"])

@app.get("/")
def read_root():
    return {"message": "API de Búsqueda Semántica de SKUs lista y Base de Datos conectada"}