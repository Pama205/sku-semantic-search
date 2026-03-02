import pytest
import httpx

# La URL de tu API viva
BASE_URL = "http://127.0.0.1:8000"

def test_live_api_root():
    """
    Test de Integración Real: Verifica que la API corriendo en el puerto 8000 responde.
    ¡Requiere que Uvicorn esté levantado!
    """
    try:
        response = httpx.get(f"{BASE_URL}/")
        assert response.status_code == 200
        
        data = response.json()
        assert "message" in data
        assert "API de Búsqueda Semántica de SKUs lista" in data["message"]
    except httpx.ConnectError:
        pytest.fail("❌ El servidor no está corriendo en el puerto 8000. ¡Asegúrate de ejecutar uvicorn primero!")

def test_live_cors_headers():
    """
    Verifica que el middleware CORS está activo en el servidor vivo.
    """
    try:
        response = httpx.options(
            f"{BASE_URL}/",
            headers={
                "Origin": "http://localhost:4200",
                "Access-Control-Request-Method": "GET",
            },
        )
        assert response.status_code == 200
        assert response.headers.get("access-control-allow-origin") == "http://localhost:4200"
    except httpx.ConnectError:
        pytest.fail("❌ El servidor no está corriendo en el puerto 8000.")