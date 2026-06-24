from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)

    app_name: str = "EV Trip Planner"
    database_url: str = "sqlite:///./ev_trip_planner.db"
    openrouteservice_api_key: str | None = None
    openchargemap_api_key: str | None = None


settings = Settings()
