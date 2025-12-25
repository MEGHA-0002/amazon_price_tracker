🛒 Amazon Price Tracker with Email Alerts & Price Visualization
📌 Project Overview

The Amazon Price Tracker is a Python-based automation project that monitors product prices on Amazon. It automatically tracks price changes, stores historical price data, sends email alerts when prices drop below a target value, and visualizes price trends using graphs.

This project demonstrates real-world skills in web scraping, automation, data storage, and visualization.

🎯 Problem Statement

Amazon product prices change frequently due to discounts, offers, and demand. Manually checking prices is inefficient. This project provides an automated solution to monitor prices and notify users when the price becomes favorable.

✅ Features

📦 Track multiple Amazon products

🔎 Robust web scraping for different Amazon page layouts

📧 Automated email alerts on price drops

🚫 Prevents duplicate email notifications

📁 Stores price history in CSV format

📈 Visualizes price trends using graphs

🔐 Secure credential handling using environment variables

⏰ Can be scheduled to run daily

🧰 Technologies Used

Python

Requests

BeautifulSoup

SMTP (Gmail)

CSV

Pandas

Matplotlib

🧠 How It Works (Logic Summary)

Reads product URLs and target prices from CSV

Fetches Amazon product pages using browser-like headers

Extracts product title and price using multiple fallback selectors

Logs price history with timestamps

Sends email alert only once when price drops

Visualizes historical prices using graphs