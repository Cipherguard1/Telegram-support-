import os
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    print("❌ Please set BOT_TOKEN env var.")
    raise SystemExit(1)

url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
res = requests.post(url, timeout=30)
print("🧹 Delete Webhook:", res.json())
