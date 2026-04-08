# =====================================================
# File: logger.py (PRODUCTION VERSION)
# =====================================================

import logging
import os
import sys
from datetime import datetime
from dotenv import load_dotenv


# ==============================
# BASE PATH (EXE SAFE)
# ==============================
if getattr(sys, 'frozen', False):
    base_path = os.path.dirname(sys.executable)
else:
    base_path = os.path.dirname(os.path.abspath(__file__))


# ==============================
# LOAD ENV
# ==============================
env_path = os.path.join(base_path, ".env")
if os.path.exists(env_path):
    load_dotenv(env_path)


# ==============================
# LOG DIRECTORY (SAFE FALLBACK)
# ==============================
LOG_DIR = os.getenv("BASE_DOWNLOAD")

if not LOG_DIR:
    # fallback if .env missing
    LOG_DIR = os.path.join(os.path.expanduser("~"), "MarketData")

# create logs folder
LOG_DIR = os.path.join(LOG_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)


# ==============================
# DAILY LOG FILE (ROTATION)
# ==============================
today = datetime.now().strftime("%Y%m%d")
log_file = os.path.join(LOG_DIR, f"run_{today}.log")


# ==============================
# LOGGER SETUP
# ==============================
logger = logging.getLogger("MarketDataEngine")
logger.setLevel(logging.INFO)

# Prevent duplicate handlers
if not logger.handlers:

    # File handler
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(logging.INFO)

    # Console handler (for debugging)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # Format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


# ==============================
# LOG FUNCTIONS
# ==============================
def log(msg):
    logger.info(msg)


def log_error(msg):
    logger.error(msg)


def log_warning(msg):
    logger.warning(msg)