from app.ai.factory import get_ai_provider

provider = get_ai_provider()

response = provider.generate(
    system_prompt="You are a financial assistant.",
    user_prompt="What is a monthly expense?",
)

print(response)