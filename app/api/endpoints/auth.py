from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.core.security import Security
from app.schemas.auth_schema import Token

router = APIRouter()

# Usuario de prueba (En un caso real, buscarías en la BD)
USER_TEST = {
    "username": "admin",
    "password": Security.get_password_hash("admin123") 
}

@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Validar usuario
    if form_data.username != USER_TEST["username"] or \
       not Security.verify_password(form_data.password, USER_TEST["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Generar Token
    access_token = Security.create_access_token(data={"sub": form_data.username})
    return {"access_token": access_token, "token_type": "bearer"}