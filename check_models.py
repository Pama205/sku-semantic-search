import os
import google.generativeai as genai
from dotenv import load_dotenv

# Cargamos tu API Key del .env
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("🔍 Buscando modelos de GENERACIÓN DE TEXTO disponibles en tu cuenta...\n")

try:
    for m in genai.list_models():
        # Filtramos solo los modelos que sirven para responder preguntas (generateContent)
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ MODELO PERMITIDO: {m.name}")
except Exception as e:
    print(f"❌ Error al consultar la API: {e}")