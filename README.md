# 🔍 SKU Semantic Search (Prueba de Concepto con RAG y Multi-LLM)

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-00a393.svg)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-pgvector-336791.svg)
![AI](https://img.shields.io/badge/AI-Gemini%20%7C%20Claude-orange.svg)

¡Hola! 👋 Bienvenido a este repositorio. 

Este proyecto es un **ejercicio de aprendizaje y desarrollo personal** que construí para poner en práctica mis conocimientos sobre integraciones de Inteligencia Artificial, bases de datos vectoriales y el desarrollo de APIs con Python. 

Mi objetivo principal era entender cómo ir más allá de un simple "chat con una IA" y construir un motor de búsqueda semántica utilizando el patrón **RAG (Retrieval-Augmented Generation)**, asegurando que la IA solo recomiende productos reales de una base de datos.

## 🎯 ¿Qué problema intenta resolver esta prueba?

Los buscadores tradicionales requieren que el usuario escriba la palabra exacta (ej. "escoba"). Quería explorar cómo hacer que un sistema entienda la *intención* (ej. "algo para limpiar el piso") y devuelva resultados relevantes, sumando una recomendación redactada por un LLM.

Además, como reto técnico personal, quise implementar un **sistema de respaldo (Failover)** para que la API no colapse si el proveedor principal de Inteligencia Artificial falla o se queda sin cuota.

```mermaid
    graph TD
        classDef user fill:#f9f9f9,stroke:#333,stroke-width:2px;
        classDef model fill:#e1f5fe,stroke:#039be5,stroke-width:2px;
        classDef db fill:#e8f5e9,stroke:#43a047,stroke-width:2px;
        classDef llm fill:#fff3e0,stroke:#fb8c00,stroke-width:2px;

        A[🔍 Consulta del Usuario]:::user -->|Texto| B(Modelo de Embedding<br/>Google Gemini):::model
        B -->|Vector 3072d| C[(Base de Datos Vectorial<br/>PostgreSQL + pgvector)]:::db
        C -->|Top 5 SKUs Recuperados| D{Motor RAG<br/>Generación de Respuesta}:::llm
        
        D -.->|Vía Principal| E[Gemini 2.5 Flash / Pro]:::llm
        D -.->|Fallback (Si Google falla)| F[Claude 3 Haiku / Sonnet]:::llm
        
        E --> G[✅ Recomendación Final + Productos]:::user
        F --> G
```

## 🏗️ Cómo funciona la Arquitectura (Paso a Paso)

El flujo de una petición está diseñado de la siguiente manera:

1. **Recepción (FastAPI + Pydantic):** La API recibe la búsqueda del usuario y valida los datos estrictamente para evitar errores de formato.
2. **Generación del Embedding:** Usando la API de **Google Gemini**, el texto del usuario se convierte en un vector de 3072 dimensiones (una representación matemática del significado de la frase).
3. **Búsqueda Vectorial (PostgreSQL + pgvector):** El sistema se conecta a la base de datos y usa "Distancia de Coseno" para encontrar los SKUs (productos) cuyos vectores sean más similares a la búsqueda del usuario.
4. **Patrón RAG:** Tomo los resultados de la base de datos y se los paso al LLM como "contexto estricto" para que genere una respuesta basada *únicamente* en esos datos reales, evitando alucinaciones.
5. **Resiliencia (Multi-LLM Fallback):** * El sistema intenta primero generar la respuesta con **Gemini**.
   * Si la API de Google falla (por red o límites de uso), el código captura el error y delega la tarea automáticamente a **Anthropic Claude**, demostrando cómo manejar la disponibilidad de servicios de terceros.

## 💻 Tecnologías Utilizadas

* **Backend:** FastAPI, Python, SQLAlchemy.
* **Base de Datos:** PostgreSQL con la extensión `pgvector` (ejecutado en Docker).
* **Integraciones AI:** SDKs de Google Generative AI y Anthropic.

## 🚀 Cómo correrlo en local

Si quieres probar este proyecto en tu máquina, sigue estos pasos:

1. **Clona el repositorio:**
    ```bash
    git clone [https://github.com/tu-usuario/sku-semantic-search.git](https://github.com/tu-usuario/sku-semantic-search.git)
    cd sku-semantic-search
    ```

2. **Crea el entorno e instala las dependencias:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: .\venv\Scripts\Activate
    pip install -r requirements.txt
    ```

3. **Configura tus variables de entorno:**
    Crea un archivo .env en la raíz con tus credenciales:
    ```bash
    PROJECT_NAME="SKU Semantic Search"
    VERSION="1.0.0"
    DATABASE_URL="postgresql://usuario:password@localhost:5435/skudb"
    GEMINI_API_KEY="tu_llave_de_google"
    ANTHROPIC_API_KEY="tu_llave_de_anthropic"
    ```

4. **Levanta la Base de Datos:**
    ```bash
    docker-compose up -d db
    ```

5. **Inicia el servidor:**
    ```bash
    python -m uvicorn app.main:app --reload
    ```

## 📝 Aprendizajes Clave

Comprendí la diferencia entre la búsqueda léxica y la búsqueda semántica en espacios vectoriales.

Aprendí a gestionar errores y respuestas asíncronas de múltiples proveedores de IA.

Mejoré mis habilidades en el modelado de datos con SQLAlchemy y Pydantic.