from abc import ABC, abstractmethod
from src.core.schemas import ProviderResponse

class LLMProvider(ABC):
    @abstractmethod
    async def evaluate(self, prompt: str) -> ProviderResponse:
        pass
