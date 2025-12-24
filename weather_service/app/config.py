"""
Configuration Settings
"""

import os
from typing import List


class Settings:
    """إعدادات التطبيق"""
    
    def __init__(self):
        # قراءة من ملف .env أولاً
        self._load_from_env_file()
        
        # OpenWeather API
        self.OPENWEATHER_API_KEY: str = os.getenv("OPENWEATHER_API_KEY", "")
        
        # Default Settings
        self.DEFAULT_LANGUAGE: str = os.getenv("DEFAULT_LANGUAGE", "ar")
        self.DEFAULT_UNITS: str = os.getenv("DEFAULT_UNITS", "metric")
        
        # Server Settings
        self.HOST: str = os.getenv("HOST", "0.0.0.0")
        self.PORT: int = int(os.getenv("PORT", "4499"))
        self.DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
        
        # CORS Settings
        self.CORS_ORIGINS: List[str] = ["*"]
    
    def _load_from_env_file(self):
        """تحميل القيم من ملف .env"""
        env_file = ".env"
        if os.path.exists(env_file):
            with open(env_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        key, value = line.split("=", 1)
                        key = key.strip()
                        value = value.strip().strip('"').strip("'")
                        # تعيين في os.environ
                        if key not in os.environ:
                            os.environ[key] = value


settings = Settings()

