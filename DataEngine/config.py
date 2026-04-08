from dotenv import load_dotenv
import os

load_dotenv()

BASE_DOWNLOAD = os.getenv("BASE_DOWNLOAD")
BASE_FINAL = os.getenv("BASE_FINAL")

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}