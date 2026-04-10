from core.requester import fetch
from core.parser import parse_google

def run(name):
    url = f"https://www.google.com/search?q={name}"
    html = fetch(url)
    return {"Google": parse_google(html, name)}
