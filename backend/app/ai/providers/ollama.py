import httpx

from app.ai.base import BaseAIProvider
from app.core.config import settings

class OllamaProvider(BaseAIProvider):
    def __init__(self):
        self.model = settings.ai_model
        self.base_url = settings.ai_base_url

    def generate(
            self,
            system_prompt : str,
            user_prompt : str
            ) -> str:
        response = httpx.post(
            f'{self.base_url}/api/chat',
            json={
                'model' : self.model,
                'messages' : [
                    {
                        'role' : 'System',
                        'content' : system_prompt
                    },
                    {
                        'role' : 'user',
                        'content' : user_prompt
                    }
                ],
                'stream' : False
            },
            timeout=120.0
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]