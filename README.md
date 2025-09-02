# Telegram Support Bot (1-to-1)

Flask + SQLite Telegram support bot for Render free plan.

## Features
- 1-to-1 chat: user ↔ admin via `/reply <user_id> <message>`
- `/users` lists saved users (persistent via SQLite)
- Keep-alive thread pings `SELF_URL` every 10 minutes
- Helper scripts to set/check/delete webhook

## Deploy on Render
1. Push this repo to GitHub and create a **Web Service** on Render.
2. Set **Environment Variables**:
   - `BOT_TOKEN` — from BotFather
   - `OWNER_ID` — your numeric Telegram user ID (get via @userinfobot)
   - `SELF_URL` — your Render URL (e.g. `https://your-bot.onrender.com/`)
3. Build Command:
   ```
   pip install -r requirements.txt
   ```
4. Start Command:
   ```
   python app.py
   ```
5. Set the webhook (pick any method):
   - **Browser** (works on iPhone):
     ```
     https://api.telegram.org/bot<BOT_TOKEN>/setWebhook?url=<SELF_URL>
     ```
   - **Script** (if you can run locally): `python set_webhook.py`

## Commands
- `/users` — list all users
- `/reply <user_id> <message>` — reply to a user
- `/start` — basic greeting

## Helper scripts
- `set_webhook.py` — set/refresh webhook using env vars
- `check_webhook.py` — print current webhook info
- `delete_webhook.py` — remove webhook (disables delivery)

## Notes
- Render free dynos may still sleep; the keep-alive reduces this.
- Do not commit `users.db` (ignored by `.gitignore`).
