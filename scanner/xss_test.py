import requests
from utils.report import add_line

payload = "<script>alert(1)</script>"

def test_xss(urls):
    print("\n[XSS TEST]")

    found = False

    for url in urls:
        try:
            test_url = url + "?q=" + payload
            r = requests.get(test_url, timeout=5)

            if payload in r.text:
                print(f"[MEDIUM] XSS detected at: {url}")
                add_line(f"[MEDIUM] XSS detected at {url}")
                found = True

        except:
            pass

    if not found:
        print("[INFO] No XSS found")
        add_line("[INFO] XSS test completed - no vulnerability found")