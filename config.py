""" Lee la configuracion del archivo .env (como dotenv en Node) """
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Le decimos de que archivo leer las variables
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Cada atributo se llena con la varibale del mismo nombre (LLM_PROVIDER, OPENAI_API_KEY, ...)
    llm_provider: str = "mock" # openai | anthropic | mock

    openai_api_key: SecretStr | None = (
        None # SecretStr: si no lo imprimis muestra **********
    )
    openai_model: str = "gpt-6-luna"

    anthropic_api_key: SecretStr | None = None
    anthropic_model: str = "claude-haiku-5-5"

# Creamos la configuracion una sola vez; los demas archivos la importan
settings = Settings()
