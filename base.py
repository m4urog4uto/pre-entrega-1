""" El 'contrato' que tienen que cumplir todos los clientes (como una interface en TS) """

from abc import ABC, abstractmethod # hace la abstraccion de una interfaz
from collections.abc import AsyncIterator

from schemas import ChatMessage, GenerationParams, ModelResponde

class BaseLLMClient(ABC):
    """ Todo cliente de LLM tiene que tener estos dos metodos """

    @abstractmethod
    async def generate( # nos da una respuesta completa de un llm
        self, messages: list[ChatMessage], params: GenerationParams
    ) -> ModelResponde:
        """ Devuelve la respuesta completa de una vez """

    @abstractmethod
    def stream( # el stream genera respuesta de a poco
        self, messages: list[ChatMessage], params: GenerationParams
    ) -> AsyncIterator[str]:
        """ Devuelve la respuesta a pedacitos (Streaming) """