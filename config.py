from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # We only define the TYPE here (e.g., str or int).
    # Since there is no "=" default value, Pydantic will FORCE 
    # the app to find these in your .env file or it won't start.
    db_host: str
    db_user: str
    db_password: str
    db_name: str
    db_port: int

    model_config = SettingsConfigDict(env_file=".env")

    @property
    def database_url(self) -> str:
        return f"mysql+mysqlconnector://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"

settings = Settings()
