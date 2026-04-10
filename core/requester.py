import requests
import time
import random
from config.settings import HEADERS, TIMEOUT

def fetch(url):
    try:
        time.sleep(random.uniform(2, 5))
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        return response.text
    except Exception as e:
        print(f"[ERROR] Request failed: {e}")
        return None
