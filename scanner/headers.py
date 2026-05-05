import requests

def check_headers(url):
    try:
        r = requests.get(url)
        headers = r.headers

        security_headers = [
            "X-Frame-Options",
            "Content-Security-Policy",
            "X-XSS-Protection"
        ]

        print("\n[HEADER ANALYSIS]")

        for h in security_headers:
            if h in headers:
                print(f"[OK] {h}")
            else:
                print(f"[MISSING] {h}")

    except:
        print("Failed to fetch headers")