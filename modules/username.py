from core.requester import fetch
from core.parser import parse_google

def run(username):
    url = f"https://www.google.com/search?q={username}"
    html = fetch(url)
    return {"Google": parse_google(html, username)}
