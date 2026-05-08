from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    GROQ_API_KEY: str 
    GROQ_MODEL: str = os.getenv("GROQ_MODEL")
    TEMPERATURE: float = 0.2

    DEFAULT_COUPON_VALIDITY_DAYS: int = 7
    DEFAULT_DISCOUNT_OPTIONS: str = "5,10,15,20"

    class Config:
        env_file = ".env"
        extra = "ignore"

    @property
    def discount_list(self) -> List[int]:
        return [int(x) for x in self.DEFAULT_DISCOUNT_OPTIONS.split(",")]


settings = Settings()
