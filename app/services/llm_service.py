import google.generativeai as genai
from anthropic import Anthropic, APIStatusError, APIConnectionError
from typing import List
from app.core.config import settings
from fastapi import HTTPException

# Instanciamos los clientes (Singleton-ish)
genai.configure(api_key=settings.GEMINI_API_KEY)
anthropic_client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)

class LLMService:
    # Configuración jerárquica
    LLM_CONFIG = [
        {
            "provider": "google",
            "models": [
                'models/gemini-2.5-flash', 
                'models/gemini-flash-latest', 
                'models/gemini-2.5-pro'
            ]
        },
        {
            "provider": "anthropic",
            "models": ['claude-3-haiku-20240307', 'claude-3-5-sonnet-20240620']
        }
    ]

    @staticmethod
    def _call_google(model_name: str, prompt: str):
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        return response.text

    @staticmethod
    def _call_anthropic(model_name: str, prompt: str):
        # Usamos la estructura de la documentación: client.messages.create
        message = anthropic_client.messages.create(
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}],
            model=model_name,
        )
        # En Anthropic, la respuesta viene en una lista de bloques de contenido
        return message.content[0].text

    @staticmethod
    def get_embedding(text: str):
        """
        Genera el vector numérico (embedding) usando Google Gemini.
        Indispensable para la búsqueda en pgvector.
        """
        try:
            # Importante: Usamos el modelo específico de embeddings
            result = genai.embed_content(
                model="models/gemini-embedding-001", # O el que estés usando
                content=text.replace("\n", " "),
                task_type="retrieval_query"
            )
            return result['embedding']
        except Exception as e:
            print(f"❌ Error al generar embedding: {e}")
            raise e
        
    @staticmethod
    def generate_answer(query: str, context: str) -> str:
        prompt = (
            f"Eres un analista de Listo ERP. Basado en este contexto:\n{context}\n\n"
            f"Pregunta: {query}\nRespuesta profesional y breve:"
        )

        for entry in LLMService.LLM_CONFIG:
            provider = entry["provider"]
            for model_name in entry["models"]:
                try:
                    if provider == "google":
                        res = LLMService._call_google(model_name, prompt)
                    elif provider == "anthropic":
                        res = LLMService._call_anthropic(model_name, prompt)
                    
                    return f"[{provider.upper()} - {model_name}] {res}"
                
                except (APIStatusError, APIConnectionError) as e:
                    print(f"⚠️ Error de red/status en {provider} ({model_name}): {e}")
                    continue 
                except Exception as e:
                    print(f"❌ Error inesperado en {model_name}: {str(e)[:50]}")
                    continue

        return "Lo sentimos, el servicio de recomendaciones no está disponible."