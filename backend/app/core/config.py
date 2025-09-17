"""Application configuration settings."""

import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""
    
    # Database
    database_url: str = "postgresql://username:password@localhost:5432/excel_interviewer"
    redis_url: str = "redis://localhost:6379"
    
    # OpenAI
    openai_api_key: str = ""
    
    # Security
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Application
    environment: str = "development"
    debug: bool = True
    api_v1_prefix: str = "/api/v1"
    
    # Interview Settings
    max_questions_per_interview: int = 8
    min_questions_per_interview: int = 5
    interview_timeout_minutes: int = 60
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
