# 🛡️ WebShield - Web Vulnerability Scanner

WebShield is a Python-based cybersecurity tool designed to perform **automated web application vulnerability assessment**.

## 🚀 Features

* 🔍 Web crawler (link discovery)
* 💉 SQL Injection detection (basic + UNION-based)
* 💣 XSS detection (reflected)
* 🛡️ Security header analysis
* 📄 Report generation

## 🧪 Usage

```bash
python main.py
```

## 📦 Requirements

```bash
pip install -r requirements.txt
```

## ⚠️ Disclaimer

This tool is for educational purposes only.
Do NOT scan systems without proper authorization.

## 📸 Demo

<img width="813" height="212" alt="image" src="https://github.com/user-attachments/assets/d5ea704d-e207-4154-945e-0a2d23f15ca8" />

## 🧠 How It Works

1. Crawls the target website and collects links
2. Tests endpoints for SQL Injection vulnerabilities
3. Performs XSS payload reflection checks
4. Analyzes HTTP security headers
5. Generates a structured vulnerability report

## 📁 Project Structure

```
WebShield/
│
├── main.py
├── scanner/
│   ├── crawler.py
│   ├── sql_injection.py
│   ├── xss_test.py
│   ├── headers.py
│
├── utils/
│   ├── report.py
├── requirements.txt
```

## 🚀 Future Improvements

* GUI version using Tkinter
* PDF report generation
* Advanced crawling (depth-based scanning)
* Subdomain enumeration
* Improved vulnerability detection accuracy

## 👨‍💻 Author

Muhammad Zayam Sabir
