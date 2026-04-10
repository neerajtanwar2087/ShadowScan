from bs4 import BeautifulSoup
import urllib.parse

def parse_google(html, keyword):
    results = []
    soup = BeautifulSoup(html, "html.parser")

    for a in soup.find_all("a"):
        href = a.get("href")

        if href and "/url?q=" in href:
            try:
                link = href.split("/url?q=")[1].split("&")[0]
                link = urllib.parse.unquote(link)

                if "google.com" not in link:
                    text = a.get_text().strip()
                    if text:
                        results.append((link, text))
            except:
                continue

    return results[:10]
