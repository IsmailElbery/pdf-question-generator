"""
Configuration management for the PDF Question Service.
Loads settings from environment variables.
"""

from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.

    Attributes:
        anthropic_api_key: Your Claude API key from Anthropic
        app_name: Name of the application
        app_version: Version number
        debug: Enable debug mode
        default_num_questions: Default number of questions to generate
        max_num_questions: Maximum allowed questions per request
    """

    anthropic_api_key: str = Field(..., alias="ANTHROPIC_API_KEY")
    app_name: str = Field(default="PDF Question Generator", alias="APP_NAME")
    app_version: str = Field(default="1.0.0", alias="APP_VERSION")
    debug: bool = Field(default=True, alias="DEBUG")
    default_num_questions: int = Field(default=5, alias="DEFAULT_NUM_QUESTIONS")
    max_num_questions: int = Field(default=20, alias="MAX_NUM_QUESTIONS")

    class Config:
        # Load from .env file
        env_file = ".env"
        env_file_encoding = "utf-8"
        # Allow reading by alias or field name
        populate_by_name = True


# Create a global settings instance
settings = Settings()
