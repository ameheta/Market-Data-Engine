import os
import re
import pandas as pd
from datetime import datetime

# ==============================
# NSE HOLIDAYS (OFFICIAL 2026)
# ==============================
NSE_HOLIDAYS_2026 = {
    "2026-01-15",
    "2026-01-26",
    "2026-03-03",
    "2026-03-26",
    "2026-03-31",
    "2026-04-03",
    "2026-04-14",
    "2026-05-01",
    "2026-05-28",
    "2026-06-26",
    "2026-09-14",
    "2026-10-02",
    "2026-10-20",
    "2026-11-10",
    "2026-11-24",
    "2026-12-25",
}

# ==============================
# CHECK HOLIDAY
# ==============================
def is_nse_holiday(dt):
    return dt.strftime("%Y-%m-%d") in NSE_HOLIDAYS_2026


# ==============================
# CHECK WEEKEND
# ==============================
def is_weekend(dt):
    return dt.weekday() >= 5


# ==============================
# SAVE FOLDER STRUCTURE
# ==============================
def get_save_folder(base, dt):
    return os.path.join(base, dt.strftime("%Y"), dt.strftime("%b"))


# ==============================
# EXTRACT DATE FROM FILE NAME
# ==============================
def extract_date_from_name(name):
    match = re.search(r'(\d{8})', name)

    if match is None:
        print(f"❌ Date not found in filename: {name}")
        return None

    try:
        return pd.to_datetime(match.group(1), format="%d%m%Y").strftime("%Y%m%d")
    except Exception as e:
        print(f"❌ Date parse error: {name} → {e}")
        return None


# ==============================
# UNIVERSAL CLEANER (IMPORTANT)
# ==============================
def clean_dataframe(df):
    # Clean column names
    df.columns = df.columns.str.strip()

    # Clean values
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].astype(str).str.strip()

    return df


# ==============================
# SYMBOL CLEANER (🔥 NEW)
# ==============================
def clean_symbol(symbol):
    if isinstance(symbol, str):
        return symbol.replace(" ", "").strip()
    return symbol