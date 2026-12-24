from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "NEXUS SKY"
    environment: str = "development"
    database_path: str = "./data/nexus_sky.db"
    api_token: str = ""
    owner_token: str = ""
    cors_origins: str = "http://127.0.0.1:5173,http://localhost:5173"
    ollama_base_url: str = "http://127.0.0.1:11434"
    local_model: str = "qwen2.5:7b"
    cloud_base_url: str = ""
    cloud_model: str = ""
    cloud_api_key: str = ""
    model_timeout_seconds: float = 90.0

    model_config = SettingsConfigDict(env_file=".env", env_prefix="NEXUS_", extra="ignore")

    @property
    def allowed_origins(self) -> list[str]:
        return [item.strip() for item in self.cors_origins.split(",") if item.strip()]


settings = Settings()
