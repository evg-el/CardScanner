# 🃏 Pokemon Card Scanner & Price Tracker

An automated Python tool that scans physical Pokemon cards using a webcam, identifies them using AI, fetches real-time market prices, and logs the data to Google Sheets.

## 🚀 How It Works

1.  **Scan:** The program captures the card image via webcam using **OpenCV**.
2.  **Recognize:** It extracts the card name from the image using **EasyOCR** (Deep Learning).
3.  **Search:** It automates a real browser (**Selenium**) to search for the card on Cardmarket and extract the current price, bypassing anti-bot protections.
4.  **Save:** The data (Card Name, Price, Link, Date) is automatically appended to a **Google Spreadsheet**.

## 🛠 Tech Stack

* **Python 3.13**
* **OpenCV** (Computer Vision & Image Capture)
* **EasyOCR** (AI Text Recognition)
* **Selenium** (Web Scraping & Browser Automation)
* **gspread** (Google Sheets API Integration)

---
*Created for educational purposes and personal collection management.*