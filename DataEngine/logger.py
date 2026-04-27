# =====================================================
# File: logger.py (ENTERPRISE++ VERSION)
# =====================================================

import logging
import os
import sys
from datetime import datetime, timedelta
from dotenv import load_dotenv
from typing import Callable, Optional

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
# LOG DIRECTORY (SAFE)
# ==============================
from typing import cast

LOG_DIR_ENV = os.getenv("BASE_DOWNLOAD")

if LOG_DIR_ENV is None or LOG_DIR_ENV.strip() == "":
    LOG_DIR: str = os.path.join(os.path.expanduser("~"), "MarketData")
else:
    LOG_DIR: str = LOG_DIR_ENV

LOG_DIR = os.path.join(LOG_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

# ==============================
# DAILY LOG FILE
# ==============================
today = datetime.now().strftime("%Y%m%d")
log_file = os.path.join(LOG_DIR, f"run_{today}.log")

# ==============================
# LOGGER SETUP
# ==============================
logger = logging.getLogger("MarketDataEngine")
logger.setLevel(logging.INFO)
logger.propagate = False  # 🔥 Prevent duplicate logs

if not logger.handlers:

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    console_handler = logging.StreamHandler()

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

# ==============================
# CLEAN OLD LOGS
# ==============================
def cleanup_logs(days: int = 7):
    try:
        now = datetime.now()

        for f in os.listdir(LOG_DIR):
            if f.startswith("run_") and f.endswith(".log"):
                path = os.path.join(LOG_DIR, f)

                try:
                    file_time = datetime.fromtimestamp(os.path.getmtime(path))

                    if now - file_time > timedelta(days=days):
                        os.remove(path)

                except Exception:
                    pass

    except Exception:
        pass


cleanup_logs()

# ==============================
# UI CALLBACK (THREAD SAFE)
# ==============================
ui_callback: Optional[Callable[[str], None]] = None


def set_ui_logger(callback: Callable[[str], None]):
    global ui_callback
    ui_callback = callback


# ==============================
# SAFE UI CALL (NO CRASH)
# ==============================
def _safe_ui(msg: str):
    try:
        if ui_callback is not None:
            ui_callback(msg)
    except Exception:
        pass


# ==============================
# LOG FUNCTIONS
# ==============================
def log(msg: str):
    logger.info(msg)
    _safe_ui(msg)


def log_error(msg: str):
    logger.error(msg, exc_info=True)
    _safe_ui(f"❌ {msg}")


def log_warning(msg: str):
    logger.warning(msg)
    _safe_ui(f"⚠ {msg}")