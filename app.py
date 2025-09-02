import os
import threading
import time
import requests
import sqlite3
from flask import Flask, request

app = Flask(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = os.getenv("OWNER_ID")  # Your Telegram ID (as string)
BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/"
SELF_URL = os.getenv("SELF_URL")  # Your Render app URL (https://yourapp.onrender.com/)

DB_FILE = "users.db"

# ---------------- Database Setup ----------------
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            chat_id TEXT PRIMARY KEY,
            username TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_user(chat_id, username):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO users (chat_id, username) VALUES (?, ?)", (chat_id, username))
    conn.commit()
    conn.close()

def get_all_users():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT chat_id, username FROM users")
    users = c.fetchall()
    conn.close()
    return users
# ------------------------------------------------


def send_message(chat_id, text):
    try:
        requests.post(BASE_URL + "sendMessage", json={"chat_id": chat_id, "text": text}, timeout=15)
    except Exception as e:
        print("send_message error:", e)


@app.route("/", methods=["GET"])
def home():
    return "Bot is running ✅", 200


@app.route("/", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}

    if "message" in data:
        chat_id = str(data["message"]["chat"]["id"])
        text = data["message"].get("text", "")
        username = data["message"].get("from", {}).get("username", "NoUsername")

        # If message is from admin
        if chat_id == OWNER_ID:
            if text.startswith("/reply"):
                parts = text.split(" ", 2)
                if len(parts) >= 3:
                    target_id = parts[1]
                    reply_text = parts[2]
                    send_message(target_id, f"👨‍💼 Admin: {reply_text}")
                    send_message(OWNER_ID, f"✅ Sent to {target_id}")
                else:
                    send_message(OWNER_ID, "⚠️ Usage: /reply <user_id> <message>")

            elif text == "/users":
                users = get_all_users()
                if users:
                    user_list = "\n".join([f"{uid} (@{uname})" for uid, uname in users])
                    send_message(OWNER_ID, "📋 Users:\n" + user_list)
                else:
                    send_message(OWNER_ID, "No users yet.")

            elif text == "/start":
                send_message(OWNER_ID, "Use /users to list users, or /reply <user_id> <message> to answer.")

        else:
            # Normal user → save them and forward message to admin with reply command
            save_user(chat_id, username)
            if text == "/start":
                send_message(chat_id, "Hi! Type your message and the admin will reply.")
            else:
                send_message(
                    OWNER_ID,
                    f"📩 From @{username} [{chat_id}]: {text}\n\nReply with:\n/reply {chat_id} <your message>"
                )
                send_message(chat_id, "✅ Your message has been sent to the admin.")

    return "ok", 200


# Background job to ping itself
def keep_alive():
    while True:
        try:
            if SELF_URL:
                r = requests.get(SELF_URL, timeout=15)
                print(f"Pinged {SELF_URL} → {r.status_code}")
        except Exception as e:
            print(f"Ping failed: {e}")
        time.sleep(600)  # every 10 minutes


if __name__ == "__main__":
    if not BOT_TOKEN or not OWNER_ID:
        print("⚠️ BOT_TOKEN and OWNER_ID must be set as environment variables.")
    init_db()
    threading.Thread(target=keep_alive, daemon=True).start()
    app.run(host="0.0.0.0", port=5000)
