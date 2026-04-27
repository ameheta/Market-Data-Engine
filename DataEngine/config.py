from dotenv import load_dotenv
import os
import sys

# ==============================
# HANDLE EXE & SCRIPT PATH
# ==============================
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)   # EXE location
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==============================
# LOAD .ENV FROM BASE DIR
# ==============================
env_path = os.path.join(BASE_DIR, ".env")

if os.path.exists(env_path):
    load_dotenv(env_path)
    print(f"✅ Loaded .env from: {env_path}")

# ==============================
# CONFIG VALUES (WITH FALLBACK)
# ==============================
BASE_DOWNLOAD = os.getenv("BASE_DOWNLOAD") or os.path.join(BASE_DIR, "Data")
BASE_FINAL = os.getenv("BASE_FINAL") or os.path.join(BASE_DIR, "Data", "Processed")

# ==============================
# CREATE FOLDERS (SAFE)
# ==============================
os.makedirs(BASE_DOWNLOAD, exist_ok=True)
os.makedirs(BASE_FINAL, exist_ok=True)

# ==============================
# REQUEST HEADERS
# ==============================
HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "en-US,en;q=0.9",
}