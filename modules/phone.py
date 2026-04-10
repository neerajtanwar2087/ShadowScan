from core.requester import fetch
from core.parser import parse_google

def run(phone):
    url = f"https://www.google.com/search?q={phone}"
    html = fetch(url)
    return {"Google": parse_google(html, phone)}
