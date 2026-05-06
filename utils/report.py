from datetime import datetime

report_data = []

def add_line(text):
    report_data.append(text)

def generate_report(url):
    filename = "report.txt"

    with open(filename, "w") as f:
        f.write("====================================\n")
        f.write("        WEBSHIELD REPORT\n")
        f.write("====================================\n\n")

        f.write(f"Target: {url}\n")
        f.write(f"Date: {datetime.now()}\n\n")

        f.write("----- FINDINGS -----\n")

        if not report_data:
            f.write("No vulnerabilities detected.\n")

        for line in report_data:
            f.write(line + "\n")

        f.write("\n----- END OF REPORT -----\n")

    print("\n[+] Report saved as report.txt")