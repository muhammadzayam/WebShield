import requests
from bs4 import BeautifulSoup

def crawl(url):
    print("[*] Crawling:", url)

    try:
        res = requests.get(url)
        soup = BeautifulSoup(res.text, "html.parser")

        links = set()

        for a in soup.find_all("a", href=True):
            link = a["href"]
            if link.startswith("/"):
                link = url + link
            links.add(link)

        print(f"[+] Found {len(links)} links")
        return list(links)

    except:
        print("[-] Crawling failed")
        return []