"""Modelos de datos con Pydantic (SON COMO LOS SCHEMAS DE ZOD EN TYPESCRIPT)

Pydantic revisa los datos al crearlos: si algo no cumple, lanza un error.
"""

from typing import Literal
from pydantic import BaseModel, Field

class ChatMessage(BaseModel):
    """ Un mensaje de la conversacion """
    role: Literal["system", "user", "assistant"] # solo acepta estos 3 valores
    content: str = Field(min_length=1) # el texto no puede estar vacio

class GenerationParams(BaseModel):
    """ Parametros para pedir una respuesta al modelo. """

    temperature: float | None = Field(
        default=None, ge=0, le=2
    ) # ge = mayor o igual, le = menor o igual
    max_tokens: int = Field(default=300, gt=0) # gt = mayor que


class ModelResponse(BaseModel):
    """ La respuesta, con el mismo formato venga de OpenAI, Anthropic o el mock """

    provider: str
    content: str


# Alias por compatibilidad con el enunciado del ejercicio
ModelConfig = GenerationParams
