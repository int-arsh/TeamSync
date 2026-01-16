from tkinter import PROJECTING
from passlib.tests.test_ext_django import settings
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "TeamSync"
    
    DATABASE_URL: str
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES = 60
    
    class Config:
        env_file = ".env"       
        
settings = Settings()