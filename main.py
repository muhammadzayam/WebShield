from colorama import Fore, Style, init
init(autoreset=True)

from scanner.crawler import crawl
from scanner.sql_injection import test_sql
from scanner.xss_test import test_xss
from scanner.headers import check_headers
from utils.report import add_line, generate_report


def banner():
    print(Fore.CYAN + """
==================================
   WebShield - Pentest Scanner
          -------------
==================================
""" + Style.RESET_ALL)

def main():
    banner()

    url = input("Enter target URL (http/https): ")

    print(Fore.YELLOW + "\n[1] Crawling target...")
    pages = crawl(url)

    print(Fore.YELLOW + "\n[2] Testing SQL Injection...")
    test_sql(pages)

    print(Fore.YELLOW + "\n[3] Testing XSS...")
    test_xss(pages)

    print(Fore.YELLOW + "\n[4] Checking Security Headers...")
    check_headers(url)
    
    generate_report(url)

if __name__ == "__main__":
    main()

    