import requests
import time
import os
from config import HEADERS

# ==============================
# SESSION (IMPORTANT FOR NSE)
# ==============================
session = requests.Session()

def init_session():
    try:
        session.get("https://www.nseindia.com", headers=HEADERS, timeout=10)
    except:
        pass


init_session()


# ==============================
# DOWNLOAD FUNCTION (ROBUST)
# ==============================
def download(url, path, retries=3):
    for attempt in range(1, retries + 1):
        try:
            print(f"⬇ Downloading ({attempt}/{retries}): {url}")

            with session.get(url, headers=HEADERS, timeout=15, stream=True) as r:

                if r.status_code == 200:
                    # Ensure folder exists
                    os.makedirs(os.path.dirname(path), exist_ok=True)

                    # Write in chunks (safe for large files)
                    with open(path, "wb") as f:
                        for chunk in r.iter_content(chunk_size=8192):
                            if chunk:
                                f.write(chunk)

                    print(f"✅ Downloaded: {path}")
                    return True

                else:
                    print(f"❌ Failed ({r.status_code})")

        except Exception as e:
            print(f"⚠ Error: {e}")

        # Wait before retry
        time.sleep(2)

    print(f"❌ Download Failed after {retries} attempts: {url}")
    return False