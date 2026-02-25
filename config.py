from dotenv import load_dotenv
from pathlib import Path
import os

env_path = Path.cwd() / '.env'
load_dotenv(dotenv_path=env_path)

class AppConfig:
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = os.getenv('PORT', 5000)
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    MONGODB_URI = os.getenv('MONGODB_URI')
    SENTIMENT_ANALYSIS_API = os.getenv('SENTIMENT_ANALYSIS_API')
    OPENAI_API = os.getenv('OPENAI_API')
    HF_ACCESS_TOKEN = os.getenv('HF_ACCESS_TOKEN')
    SENTIMENT_COMMAND = os.getenv('SENTIMENT_COMMAND')
    TRANSLATOR_COMMAND = os.getenv('TRANSLATOR_COMMAND')