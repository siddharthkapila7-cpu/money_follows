from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    db_host : str
    db_port : int
    db_name : str
    db_user : str
    db_password : str
    jwt_secret_key: str
    ai_provider: str = "ollama"
    ai_model: str = "qwen3:4b"
    ai_base_url: str = "http://localhost:11434"

    model_config = SettingsConfigDict(
        env_file = BACKEND_DIR/'.env',
        env_file_encoding='utf-8',
    )

settings = Settings()