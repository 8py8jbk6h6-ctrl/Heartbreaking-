
import os
import requests
from flask import Flask, request

TOKEN = os.environ["BOT_TOKEN"]
URL = "https://8py8jbk6h6-ctrl.github.io/Heartbreaking-/"
API = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json or {}
    message = data.get("message", {})
    chat_id = message.get("chat", {}).get("id")
    text = message.get("text", "")

    if chat_id and text == "/start":
        keyboard = {
            "inline_keyboard": [[
                {
                    "text": "Открыть ❤️",
                    "web_app": {"url": URL}
                }
            ]]
        }

        requests.post(
            f"{API}/sendMessage",
            json={
                "chat_id": chat_id,
                "text": "Для тебя есть секретное сообщение ❤️",
                "reply_markup": keyboard
            }
        )

    return "OK"

@app.route("/set-webhook", methods=["GET"])
def set_webhook():
    address = os.environ["RENDER_EXTERNAL_URL"] + "/webhook"
    result = requests.post(
        f"{API}/setWebhook",
        json={"url": address}
    )
    return result.text
