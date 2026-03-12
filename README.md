# Auto-Reply AI Chatbot

A **Python-based AI WhatsApp auto-reply bot** that automatically reads new messages, generates a reply using a **local AI model**, and sends it back. Replies are in **Roman Urdu** and in **short, casual sentences**.

---

## Features

* Real-time detection of new WhatsApp messages
* AI-generated responses using local LLM (Mistral)
* Replies automatically in **Roman Urdu**
* Avoids duplicate replies
* Fully offline (local AI) — no cloud costs
* Desktop automation using `pyautogui` and `pyperclip`

---

## How It Works

1. Open WhatsApp on your desktop.
2. The bot continuously monitors the last few messages.
3. Ignores its own messages to prevent loops.
4. Sends new messages to the **local AI** via API.
5. Copies AI reply into WhatsApp and sends automatically.

---

## Installation

1. Clone the repo:

```bash id="x1n32g"
git clone https://github.com/aghaalidev/auto-reply-ai-chatbot.git
```

2. Install dependencies:

```bash id="j1wqk5"
pip install -r requirements.txt
```

3. Run the bot:

```bash id="t3s7f1"
python auto_reply_bot.py
```

> Make sure your **local AI server** is running on `http://localhost:11434/api/generate`.

---

## Safety Notes

* Only works with the **last few lines** of chat to avoid duplicate replies.
* AI responses are cleaned to remove extra lines or translations.
* Always test with a dummy chat before using your main account.

---

## Author

Agha Ali
