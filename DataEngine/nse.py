import pandas as pd
import os
from utils import extract_date_from_name

def process_nse_bhav(file_path, save_folder):
    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip()

    if "SERIES" not in df.columns:
        df["SERIES"] = "EQ"

    df["SYMBOL"] = df["SYMBOL"] + "_" + df["SERIES"]
    df["SYMBOL"] = df["SYMBOL"].str.replace("_BE", "_EQ").str.replace("_BZ", "_EQ").str.replace("_ST", "_SM")

    df["DATE1"] = pd.to_datetime(df["DATE1"]).dt.strftime("%Y%m%d")

    final = df[[
        "SYMBOL","DATE1","OPEN_PRICE","HIGH_PRICE","LOW_PRICE",
        "CLOSE_PRICE","TTL_TRD_QNTY","TURNOVER_LACS","NO_OF_TRADES","DELIV_PER"
    ]]

    date = final["DATE1"].iloc[0]
    final.to_csv(os.path.join(save_folder, f"NSE_EOD_{date}.csv"), index=False)


def process_nse_index(file_path, save_folder):
    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip()

    date = extract_date_from_name(file_path)
    if date is None:
        return

    df.insert(1, "Date", date)

    df = df.drop(columns=[c for c in ["Points Change","Change(%)","Div Yield"] if c in df.columns])

    final = df[[
        "Index Name","Date","Open Index Value","High Index Value",
        "Low Index Value","Closing Index Value","Volume","Turnover (Rs. Cr.)","P/E","P/B"
    ]]

    final.to_csv(os.path.join(save_folder, f"NSE_Indices_{date}.csv"), index=False)