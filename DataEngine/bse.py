# =====================================================
# Project : Data Download
# File    : DataEngine\bse.py
# Author  : Ashok Meheta
# =====================================================

import pandas as pd
import os
import zipfile
import shutil
from utils import extract_date_from_name


# ==============================
# BSE INDEX PROCESS
# ==============================
def process_bse_index(file_path, save_folder):
    try:
        df = pd.read_csv(file_path)
        df.columns = df.columns.str.strip()

        date = extract_date_from_name(file_path)
        if date is None:
            print(f"❌ Date not found in: {file_path}")
            return

        df["Date"] = date

        final = df[[
            "Index Name", "Date", "Open", "High", "Low", "Close",
            "Volume(Cr.)", "Turnover (Rs.Cr.)", "P/E", "P/B"
        ]]

        output = os.path.join(save_folder, f"BSE_Indices_{date}.csv")
        final.to_csv(output, index=False)

        print(f"✅ BSE Index Saved: {output}")

    except Exception as e:
        print(f"❌ Error in BSE Index: {e}")


# ==============================
# BSE BHAVCOPY PROCESS (FIXED)
# ==============================
def process_bse_bhav(zip_path, save_folder):
    try:
        temp = os.path.join(save_folder, "temp")

        # 🔥 IMPORTANT FIX: CLEAN TEMP FOLDER
        if os.path.exists(temp):
            shutil.rmtree(temp)

        os.makedirs(temp, exist_ok=True)

        # ==============================
        # EXTRACT ZIP
        # ==============================
        with zipfile.ZipFile(zip_path, 'r') as z:
            z.extractall(temp)

        # ==============================
        # FIND CSV FILE
        # ==============================
        csv_files = [f for f in os.listdir(temp) if f.lower().endswith(".csv")]

        if not csv_files:
            print("❌ No CSV found in ZIP")
            return

        csv_path = os.path.join(temp, csv_files[0])

        print(f"📂 Using CSV: {csv_path}")

        # ==============================
        # LOAD DATA
        # ==============================
        df = pd.read_csv(csv_path)
        df.columns = df.columns.str.strip()

        # ==============================
        # EXTRACT DATE FROM ZIP NAME
        # ==============================
        date = extract_date_from_name(zip_path)

        if date is None:
            print(f"❌ Date extraction failed: {zip_path}")
            return

        df["DATE"] = date

        # ==============================
        # FINAL FORMAT
        # ==============================
        required_cols = [
            "Sc_code", "DATE", "Open", "High", "Low", "Close",
            "No of Shares", "Turnover", "no_trades", "perc_del_qty"
        ]

        # Validate columns
        missing = [col for col in required_cols if col not in df.columns]
        if missing:
            print(f"❌ Missing columns: {missing}")
            return

        final = df[required_cols]

        # ==============================
        # SAVE OUTPUT
        # ==============================
        output = os.path.join(save_folder, f"BSE_EOD_{date}.csv")
        final.to_csv(output, index=False)

        print(f"✅ BSE Bhav Saved: {output}")

        # ==============================
        # CLEAN TEMP AFTER USE
        # ==============================
        shutil.rmtree(temp)

    except Exception as e:
        print(f"❌ Error in BSE Bhavcopy: {e}")