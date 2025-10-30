from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
  UVICORN_HOST: str = "0.0.0.0"
  UVICORN_PORT: int = 8000
  USPDS_DB_FILE: str = "./data/uspds.db"
  REGIME_MOCK: bool = True

  model_config = SettingsConfigDict(env_file=".env")


# Create a settings object to be used throughout your application
settings = Settings()
