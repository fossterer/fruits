"""Application configuration using Pydantic Settings.

Configuration is loaded from environment variables with defaults for development.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # Server configuration
    host: str = "127.0.0.1"
    port: int = 8000
    debug: bool = False
    
    # CORS configuration
    cors_origins: list[str] = ["http://localhost:3000"]
    cors_credentials: bool = True
    cors_methods: list[str] = ["*"]
    cors_headers: list[str] = ["*"]
    
    class Config:
        """Load settings from .env file if present."""
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()
