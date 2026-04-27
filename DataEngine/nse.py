import pandas as pd
import os
from utils import extract_date_from_name, clean_dataframe, clean_symbol


def process_nse_bhav(file_path, save_folder):
    df = pd.read_csv(file_path)

    # ==============================
    # CLEAN DATA (VERY IMPORTANT)
    # ==============================
    df = clean_dataframe(df)

    # ==============================
    # HANDLE SERIES
    # ==============================
    if "SERIES" not in df.columns:
        df["SERIES"] = "EQ"

    # ==============================
    # CREATE SYMBOL_SERIES (FIX SPACE ISSUE)
    # ==============================
    df["SYMBOL"] = (
        df["SYMBOL"].astype(str).str.strip() + "_" +
        df["SERIES"].astype(str).str.strip()
    )

    # Remove any leftover spaces (FINAL SAFETY)
    df["SYMBOL"] = df["SYMBOL"].apply(clean_symbol)

    # ==============================
    # APPLY VBA LOGIC
    # ==============================
    df["SYMBOL"] = (
        df["SYMBOL"]
        .str.replace("_BE", "_EQ", regex=False)
        .str.replace("_BZ", "_EQ", regex=False)
        .str.replace("_ST", "_SM", regex=False)
    )

    # ==============================
    # DATE FORMAT
    # ==============================
    df["DATE1"] = pd.to_datetime(df["DATE1"], errors="coerce").dt.strftime("%Y%m%d")

    # ==============================
    # FINAL COLUMNS
    # ==============================
    final = df[[
        "SYMBOL","DATE1","OPEN_PRICE","HIGH_PRICE","LOW_PRICE",
        "CLOSE_PRICE","TTL_TRD_QNTY","TURNOVER_LACS","NO_OF_TRADES","DELIV_PER"
    ]]

    # ==============================
    # SAVE
    # ==============================
    date = final["DATE1"].iloc[0]
    final.to_csv(os.path.join(save_folder, f"NSE_EOD_{date}.csv"), index=False)

    print(f"✅ NSE Bhav Processed: {date}")


def process_nse_index(file_path, save_folder):
    df = pd.read_csv(file_path)

    # ==============================
    # CLEAN DATA
    # ==============================
    df = clean_dataframe(df)

    # ==============================
    # DATE FROM FILE NAME (VBA STYLE)
    # ==============================
    date = extract_date_from_name(file_path)
    if date is None:
        return

    # Insert Date column
    df.insert(1, "Date", date)

    # Remove unwanted columns
    df = df.drop(columns=[
        c for c in ["Points Change","Change(%)","Div Yield"] if c in df.columns
    ])

    # ==============================
    # FINAL STRUCTURE
    # ==============================
    final = df[[
        "Index Name","Date","Open Index Value","High Index Value",
        "Low Index Value","Closing Index Value","Volume",
        "Turnover (Rs. Cr.)","P/E","P/B"
    ]]

    # ==============================
    # SAVE
    # ==============================
    final.to_csv(os.path.join(save_folder, f"NSE_Indices_{date}.csv"), index=False)

    print(f"✅ NSE Index Processed: {date}")