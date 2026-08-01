"""
Central app configuration. All secrets/env-specific values live here,
loaded from environment variables (see .env.example).
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    PROJECT_NAME: str = "Mama Mboga Marketplace API"
    API_V1_PREFIX: str = "/api/v1"

    # Database (defaults to local SQLite so the project runs with zero setup;
    # swap DATABASE_URL to a Postgres DSN in production)
    DATABASE_URL: str = "sqlite+aiosqlite:///./mama_mboga.db"

    # Auth
    SECRET_KEY: str = "change-me-in-production-please"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # OTP
    OTP_EXPIRY_MINUTES: int = 5
    OTP_LENGTH: int = 5

    # Africa's Talking (SMS + USSD)
    AT_USERNAME: str = "sandbox"
    AT_API_KEY: str = ""
    AT_SENDER_ID: str = ""

    # M-Pesa Daraja
    MPESA_CONSUMER_KEY: str = ""
    MPESA_CONSUMER_SECRET: str = ""
    MPESA_SHORTCODE: str = "174379"
    MPESA_PASSKEY: str = ""
    MPESA_CALLBACK_URL: str = "https://your-domain.example.com/api/v1/payments/mpesa/callback"
    MPESA_ENV: str = "sandbox"  # sandbox | production

    # Geo
    DEFAULT_SEARCH_RADIUS_KM: float = 3.0


settings = Settings()
