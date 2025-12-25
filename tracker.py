import requests
from bs4 import BeautifulSoup
import smtplib
import os
import csv
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

#  EMAIL CONFIG
SENDER_EMAIL = os.getenv("EMAIL_USER")
APP_PASSWORD = os.getenv("EMAIL_PASS")
RECEIVER_EMAIL = SENDER_EMAIL

if not SENDER_EMAIL or not APP_PASSWORD:
    print("❌ Email credentials not found in environment variables")
    exit()


HEADERS = {
    "User-Agent":
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36",
    "Accept-Language": "en-IN,en;q=0.9"
}

#SENT ALERTS 
alerted = set()
if os.path.exists("sent_alerts.txt"):
    with open("sent_alerts.txt", "r", encoding="utf-8") as f:
        alerted = set(line.strip() for line in f.readlines())

# READ PRODUCTS 
with open("products.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    products = list(reader)

# MAIN 
for product in products:
    url = product["url"]
    target_price = int(product["target_price"])

    print("\nChecking:", url)

    response = requests.get(url, headers=HEADERS)
    if response.status_code != 200:
        print("❌ Failed to fetch page")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    #  TITLE 
    title_tag = soup.find(id="productTitle")
    if not title_tag:
        print("❌ Title not found")
        continue

    title = title_tag.get_text(strip=True)

    price = None

    price_ids = [
        "priceblock_dealprice",
        "priceblock_ourprice",
        "priceblock_saleprice"
    ]

    for pid in price_ids:
        tag = soup.find(id=pid)
        if tag:
            text = tag.get_text(strip=True)
            digits = "".join(c for c in text if c.isdigit())
            if digits:
                price = int(digits)
                break

    if price is None:
        price_classes = [
            "a-price-whole",
            "a-offscreen"
        ]
        for cls in price_classes:
            tag = soup.find("span", class_=cls)
            if tag:
                text = tag.get_text(strip=True)
                digits = "".join(c for c in text if c.isdigit())
                if digits:
                    price = int(digits)
                    break

    if price is None:
        print("❌ Price not found for", title)
        continue

    print(f"{title} → ₹{price}")

    #  SAVE PRICE HISTORY 
    with open("price_history.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now(), title, price])

    #  EMAIL ALERT (SEND ONLY ONCE)
    if price <= target_price and url not in alerted:
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECEIVER_EMAIL
        msg["Subject"] = "🔥 Amazon Price Drop Alert"

        body = f"""
Price Drop Alert!

Product: {title}
Current Price: ₹{price}
Target Price: ₹{target_price}

Buy now:
{url}
"""
        msg.attach(MIMEText(body, "plain"))

        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.send_message(msg)
            server.quit()

            print("✅ Email sent")

            with open("sent_alerts.txt", "a", encoding="utf-8") as f:
                f.write(url + "\n")

        except Exception as e:
            print("❌ Email failed:", e)

    elif price <= target_price:
        print("ℹ️ Price below target, email already sent earlier")
    else:
        print("⏳ Price not below target yet")
