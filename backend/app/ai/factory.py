from app.ai.base import BaseAIProvider
from app.ai.providers.ollama import OllamaProvider
from app.core.config import settings

def get_ai_provider() -> BaseAIProvider:
    if settings.ai_provider == 'ollama':
        return OllamaProvider()

    raise ValueError(
        f'Unsupported AI Provider: {settings.ai_provider}'
    )