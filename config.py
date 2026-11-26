import os
import secrets
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "static/uploads")
INTERMEDIATE_FILES_FOLDER = os.path.join(BASE_DIR, "static/intrf")
MAX_CONTENT_LENGTH = 20 * 1024 * 1024
# Falls back to a random key so the app runs without a .env file
SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_hex(32)
DEBUG = os.getenv("FLASK_DEBUG") == "1"

ALLOWED_EXTENSIONS = {'wav', 'mp3', 'm4a'}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
if os.path.exists(UPLOAD_FOLDER):
    os.chmod(UPLOAD_FOLDER, 0o755)