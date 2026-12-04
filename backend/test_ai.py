from app.ai.base import BaseAIProvider
from app.ai.providers.ollama import OllamaProvider

class TestProvider(BaseAIProvider):
    def generate(
            self,
            system_prompt : str,
            user_prompt : str,
            ) -> str:
        return f'System: {system_prompt} \n User: {user_prompt}'

# provider = TestProvider()

# response = provider.generate(
#     'You are a financial assisstant',
#     'Why did my spending increase?'
# )
# print(response)



provider = OllamaProvider()

response = provider.generate(
    system_prompt="You are a helpful financial assistant.",
    user_prompt="Explain what monthly expenses mean in simple terms.",
)

print(response)