import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0"
}

def crawl(url):
    print("[*] Crawling:", url)

    links = set()

    try:
        res = requests.get(url, headers=headers, timeout=5)
        soup = BeautifulSoup(res.text, "html.parser")

        for a in soup.find_all("a", href=True):
            link = a["href"]

            if link.startswith("/"):
                link = url.rstrip("/") + link

            if link.startswith("http"):
                links.add(link)

    except Exception as e:
        print("Crawling error:", e)

    if not links:
        print("[INFO] No links found, scanning main URL only")
        links.add(url)

    print(f"[+] Found {len(links)} links")
    return list(links)