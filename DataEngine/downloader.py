import requests
from config import HEADERS

session = requests.Session()
session.get("https://www.nseindia.com", headers=HEADERS)


def download(url, path):
    try:
        r = session.get(url, headers=HEADERS, timeout=10)

        if r.status_code == 200:
            with open(path, "wb") as f:
                f.write(r.content)

            print(f"✅ Downloaded: {path}")
            return True   # ✅ IMPORTANT

        else:
            print(f"❌ Failed ({r.status_code}): {url}")
            return False  # ❌

    except Exception as e:
        print(f"⚠ Error: {url} -> {e}")
        return False  # ❌