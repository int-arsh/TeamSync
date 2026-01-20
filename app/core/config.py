from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # App
    APP_NAME: str = "TeamSync"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"
    
    # Databse
    DATABASE_URL: str

    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60*24 # 24 hours
    
    class Config:
        env_file = ".env" 
        case_sensitive = True      
        
settings = Settings()