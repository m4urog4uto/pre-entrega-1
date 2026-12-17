# Pre-entrega 1: Unified Async LLM Client

Cliente asíncrono y unificado en **Python 3.12** para interactuar con distintos proveedores de LLM (**OpenAI**, **Anthropic** y un cliente **Mock** local) bajo una misma interfaz, con validación mediante **Pydantic**, soporte de **streaming** y manejo controlado de errores de red y límites de tasa (*rate limit*).

## Estructura del proyecto

- `schemas.py`: Modelos Pydantic `ChatMessage`, `GenerationParams` (con alias `ModelConfig`) y `ModelResponse`.
- `base.py`: Clase abstracta `BaseLLMClient` con los métodos `generate()` y `stream()`.
- `config.py`: Carga las variables de entorno desde `.env` usando `pydantic-settings`.
- `cliente_openai.py`: Implementación `OpenAIClient` usando `AsyncOpenAI`.
- `cliente_anthropic.py`: Implementación `AnthropicClient` usando `AsyncAnthropic`.
- `cliente_mock.py`: Implementación `MockClient` para pruebas locales sin consumir API.
- `fabrica.py`: Factory/Manager (`crear_cliente`, `generar_con_reintentos` y `AsyncLLMManager`) con reintentos ante errores temporales, timeout y captura de errores de API.
- `main.py`: Script de validación que ejecuta una consulta en modo normal y en modo streaming.
- `.env.example`: Plantilla con las variables de entorno necesarias.

## Requisitos e instalación

1. Tener instalado **Python 3.12**.
2. Crear y activar el entorno virtual:

   **Windows (PowerShell):**
   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**
   ```bash
   python3.12 -m venv .venv
   source .venv/bin/activate
   ```

3. Instalar las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Variables de entorno

Copia `.env.example` a `.env` y completa los valores según el proveedor que quieras usar:

```env
LLM_PROVIDER=anthropic

OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-6-luna

ANTHROPIC_API_KEY=sk-ant-...
ANTHROPIC_MODEL=claude-haiku-5-5
```

- `LLM_PROVIDER`: Proveedor activo (`openai`, `anthropic` o `mock`).
- `OPENAI_API_KEY`: Tu API key de OpenAI (necesaria si `LLM_PROVIDER=openai`).
- `OPENAI_MODEL`: Modelo de OpenAI a utilizar.
- `ANTHROPIC_API_KEY`: Tu API key de Anthropic (necesaria si `LLM_PROVIDER=anthropic`).
- `ANTHROPIC_MODEL`: Modelo de Anthropic a utilizar.

> **Importante:** No subas el archivo `.env` al repositorio (ya está incluido en `.gitignore`).

## Ejecución

Con el entorno virtual activado y el `.env` configurado, ejecuta:

```bash
python main.py
```

El script enviará la pregunta `"¿Qué es la entropía?"` primero en **modo normal** (esperando la respuesta completa con reintentos ante errores de red o rate limit) y luego en **modo streaming** (imprimiendo los fragmentos de texto a medida que llegan).
