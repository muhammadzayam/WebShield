import requests

payloads = ["'", "' OR '1'='1", '" OR "1"="1']

def test_sql(urls):
    for url in urls:
        for payload in payloads:
            try:
                test_url = url + payload
                r = requests.get(test_url)

                errors = ["sql", "mysql", "syntax", "error"]

                if any(e in r.text.lower() for e in errors):
                    print("[!] Possible SQL Injection at:", url)
                    break

            except:
                pass