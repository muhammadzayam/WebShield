import requests

payload = "<script>alert(1)</script>"

def test_xss(urls):
    for url in urls:
        try:
            r = requests.get(url + payload)

            if payload in r.text:
                print("[!] Possible XSS vulnerability:", url)

        except:
            pass