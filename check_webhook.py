import os
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    print("❌ Please set BOT_TOKEN env var.")
    raise SystemExit(1)

url = f"https://api.telegram.org/bot{BOT_TOKEN}/getWebhookInfo"
res = requests.get(url, timeout=30)
print("ℹ️ Current Webhook:", res.json())
