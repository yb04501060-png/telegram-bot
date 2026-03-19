from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "8719388856:AAHnSk8WbZI5ku05hnP2ccGYuf1F8m7f3ww"
CHAT_ID = "6330360572"

def send_alert(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=data)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    message = data.get("message", "No message received")
    send_alert(message)
    return {"status": "ok"}

@app.route('/')
def home():
    return "Bot is running"

if __name__ == "__main__":
    app.run()