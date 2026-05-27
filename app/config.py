from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    company_name: str = "argent ACPE"
    motto: str = "A Company Proving Everything"
    environment: str = "development"

    model_config = SettingsConfigDict(
        env_prefix="ACPE_",
        env_file=".env",
        env_file_encoding="utf-8",
    )


settings = Settings()
