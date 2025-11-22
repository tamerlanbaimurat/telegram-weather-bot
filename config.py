"""
Configuration file for Telegram Weather Bot
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot Configuration
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "")
if not TELEGRAM_TOKEN:
    raise ValueError("TELEGRAM_TOKEN not set in environment variables")

# Weather API Configuration (Using Open-Meteo - free, no key required)
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"

# OpenRouter Configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY not set in environment variables")

OPENROUTER_API_URL = "https://openrouter.ai/api/v1"
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-oss-20b")  # Can change to other models like mistral-7b-instruct

# Application Configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

