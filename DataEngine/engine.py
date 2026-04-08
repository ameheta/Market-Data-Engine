# =====================================================
# Project : Data Download
# File    : DataEngine\engine.py
# =====================================================

from datetime import timedelta
import os
from downloader import download
from utils import is_weekend, is_nse_holiday, get_save_folder
from nse import process_nse_bhav, process_nse_index
from bse import process_bse_index, process_bse_bhav
from config import BASE_DOWNLOAD, BASE_FINAL
from logger import log


# ==============================
# DATE RANGE
# ==============================
def daterange(start_date, end_date):
    for n in range((end_date - start_date).days + 1):
        yield start_date + timedelta(n)


# ==============================
# SAFE PROCESS FUNCTION
# ==============================
def safe_process(func, path, final, name):
    if not os.path.exists(path):
        log(f"⏭ Skipped (Missing File): {name}")
        return

    try:
        func(path, final)
        log(f"✅ Processed: {name}")
    except Exception as e:
        log(f"❌ Error in {name}: {e}")


# ==============================
# MAIN ENGINE
# ==============================
def run_with_ui(start, end, ui):
    dates = list(daterange(start, end))
    total = len(dates)

    log(f"🚀 Running from {start.date()} → {end.date()}")

    for i, dt in enumerate(dates, start=1):

        percent = int((i / total) * 100)

        # ==============================
        # 🔥 SKIP LOGIC (WEEKEND + HOLIDAY)
        # ==============================
        if is_weekend(dt):
            msg = f"⏭ Weekend: {dt.strftime('%d-%b')}"
            log(msg)
            ui.update_progress(percent, msg)
            continue

        if is_nse_holiday(dt):
            msg = f"⏭ NSE Holiday: {dt.strftime('%d-%b')}"
            log(msg)
            ui.update_progress(percent, msg)
            continue

        # ==============================
        # START PROCESS
        # ==============================
        log(f"📅 Processing {dt.strftime('%d-%b-%Y')}")
        ui.update_progress(percent, f"Processing {dt.strftime('%d-%b')}")

        dt1 = dt.strftime("%d%m%Y")
        dt2 = dt.strftime("%d%m%y")

        folder = get_save_folder(BASE_DOWNLOAD, dt)
        final = get_save_folder(BASE_FINAL, dt)

        os.makedirs(folder, exist_ok=True)
        os.makedirs(final, exist_ok=True)

        # ==============================
        # URLS
        # ==============================
        urls = {
            "nse_index": f"https://nsearchives.nseindia.com/content/indices/ind_close_all_{dt1}.csv",
            "nse_bhav": f"https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{dt1}.csv",
            "bse_index": f"https://www.bseindia.com/Downloads/AllIndices/AllIndices_{dt1}.csv",
            "bse_bhav": f"https://www.bseindia.com/bsedata/newbhavcopy/bhavcopy{dt2}_CSV.ZIP"
        }

        # ==============================
        # DOWNLOAD FILES
        # ==============================
        paths = {}
        status = {}

        for k, url in urls.items():
            ext = ".zip" if "ZIP" in url else ".csv"
            path = os.path.join(folder, f"{k}_{dt1}{ext}")

            success = download(url, path)

            paths[k] = path
            status[k] = success

        # ==============================
        # PROCESS FILES (SAFE)
        # ==============================
        if status.get("nse_bhav"):
            safe_process(process_nse_bhav, paths["nse_bhav"], final, "NSE Bhav")

        if status.get("nse_index"):
            safe_process(process_nse_index, paths["nse_index"], final, "NSE Index")

        if status.get("bse_index"):
            safe_process(process_bse_index, paths["bse_index"], final, "BSE Index")

        if status.get("bse_bhav"):
            safe_process(process_bse_bhav, paths["bse_bhav"], final, "BSE Bhav")

    # ==============================
    # COMPLETE
    # ==============================
    ui.update_progress(100, "✅ Completed")
    log("🎉 ALL DONE")