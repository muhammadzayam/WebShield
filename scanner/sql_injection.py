import requests
from utils.report import add_line

payloads = [
    "'",
    "' OR '1'='1",
    "' OR 1=1--",
    "' UNION SELECT NULL--",
    "' UNION SELECT NULL,NULL--"
]

def test_sql(urls):
    print("\n[SQL INJECTION TEST]")

    found = False

    for url in urls:
        for payload in payloads:
            try:
                test_url = url + payload
                r = requests.get(test_url, timeout=5)

                errors = ["sql", "mysql", "syntax", "warning"]

                if any(e in r.text.lower() for e in errors):
                    print(f"[HIGH] SQL Injection detected at: {url}")
                    add_line(f"[HIGH] SQL Injection detected at {url}")
                    found = True
                    break

            except:
                pass

    if not found:
        print("[INFO] No SQL Injection found")
        add_line("[INFO] SQL Injection test completed - no vulnerability found")