import os
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
SELF_URL = os.getenv("SELF_URL")  # e.g. https://yourapp.onrender.com/

if not BOT_TOKEN or not SELF_URL:
    print("❌ Please set BOT_TOKEN and SELF_URL as env vars.")
    raise SystemExit(1)

url = f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook"
data = {"url": SELF_URL}
res = requests.post(url, json=data, timeout=30)
print("✅ Webhook response:", res.json())
