from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "SKU Semantic Search"
    VERSION: str = "1.0.0"
    
    # Base de datos y Seguridad
    DATABASE_URL: str
    GEMINI_API_KEY: str
    ANTHROPIC_API_KEY: str
    JWT_SECRET: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"
        # Permite que las variables de entorno del sistema sobrescriban el .env
        env_file_encoding = 'utf-8'

# Instanciamos la configuración para usarla en toda la app
settings = Settings()