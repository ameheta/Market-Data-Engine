import os
import re
import pandas as pd
from datetime import datetime

# ==============================
# NSE HOLIDAYS (OFFICIAL 2026)
# ==============================
NSE_HOLIDAYS_2026 = {
    "2026-01-15",  # Municipal Election (Maharashtra)
    "2026-01-26",  # Republic Day
    "2026-03-03",  # Holi
    "2026-03-26",  # Ram Navami
    "2026-03-31",  # Mahavir Jayanti
    "2026-04-03",  # Good Friday
    "2026-04-14",  # Ambedkar Jayanti
    "2026-05-01",  # Maharashtra Day
    "2026-05-28",  # Bakri Id
    "2026-06-26",  # Muharram
    "2026-09-14",  # Ganesh Chaturthi
    "2026-10-02",  # Gandhi Jayanti
    "2026-10-20",  # Dussehra
    "2026-11-10",  # Diwali Balipratipada
    "2026-11-24",  # Guru Nanak Jayanti
    "2026-12-25",  # Christmas
}

def is_nse_holiday(dt):
    return dt.strftime("%Y-%m-%d") in NSE_HOLIDAYS_2026

def is_weekend(dt):
    return dt.weekday() >= 5

def get_save_folder(base, dt):
    return os.path.join(base, dt.strftime("%Y"), dt.strftime("%b"))

def extract_date_from_name(name):
    match = re.search(r'(\d{8})', name)

    if match is None:
        print(f"❌ Date not found: {name}")
        return None

    return pd.to_datetime(match.group(1), format="%d%m%Y").strftime("%Y%m%d")