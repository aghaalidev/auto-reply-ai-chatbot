import pyautogui  # for controlling mouse and keyboard
import pyperclip  # for copying and pasting text from clipboard
import time  # for adding delays
import requests  # for calling the local ai api


# AI Reply Function
def askAI(message):
    """
    Sends the friend's message to the local AI (Mistral) and returns
    a WhatsApp-style reply in Roman Urdu.

    Rules:
    - Reply in Roman Urdu (English letters)
    - 1 short casual sentence
    - No explanations or translations
    """
    prompt = f"""
You are Agha Ali chatting on WhatsApp.

Rules:
- Reply in Roman Urdu
- 1 short casual sentence
- No explanations or translations

Friend message: {message}

Reply:
"""
    try:
        # Call local AI API
        response = requests.post(
            "http://localhost:11434/api/generate",  # your local llm
            json={"model": "mistral", "prompt": prompt, "stream": False},
            timeout=15,  # wait max 15 seconds to avoid freezing
        )

        # get ai reply
        reply = response.json().get("response", "").strip()

        # clean reply: remove any translation text or extra newlines
        reply = reply.split("Translation")[0].split("\n")[0]

        # return the cleaned reply, or none if empty
        return reply if reply else None

    except Exception as e:
        print("Error contacting AI API:", e)
        return None  # return none if ai fails


# whatsApp Setup
print("Switch to WhatsApp window in 3 seconds...")
time.sleep(3)  # short delay to let user open whatsApp

# activate whatsApp window by clicking the icon
whatsapp_icon_x, whatsapp_icon_y = 507, 742
pyautogui.click(whatsapp_icon_x, whatsapp_icon_y)
time.sleep(1)  # allow window to become active

# coordinates for chat area where messages appear
top_x, top_y = 544, 154
bottom_x, bottom_y = 1302, 690

# coordinates for message input box
chat_input_x, chat_input_y = 580, 690

# keep track of the last message we replied to avoid duplicates
last_seen_message = None


# main Loop= continuously check for new messages
while True:
    # select chat area with mouse drag
    pyautogui.moveTo(top_x, top_y)
    pyautogui.dragTo(bottom_x, bottom_y, duration=1, button="left")
    time.sleep(1)  # wait to allow selection

    # copy selected chat to clipboard
    pyautogui.hotkey("ctrl", "c")
    pyautogui.click(bottom_x, bottom_y)  # deselect after copying
    time.sleep(1)  # allow clipboard to update

    # 3️⃣ Read chat from clipboard
    chat_history = pyperclip.paste().strip()
    if not chat_history:  # skip if clipboard is empty
        time.sleep(1)
        continue

    # split chat into individual lines and only check last 5 lines for speed
    lines = [line.strip() for line in chat_history.split("\n") if line.strip()]
    lines_to_check = lines[-5:]

    # find last message not from the bot itself
    last_message = None
    for line in reversed(lines_to_check):
        if "Agha Ali:" not in line:  # skip bot messages
            last_message = line
            break

    if not last_message:  # no new friend message
        time.sleep(1)
        continue

    # remove timestamp or sender name
    if "]" in last_message:  # format: [9:38 PM, 3/7/2026] Name: Message
        message_text = last_message.split("]", 1)[-1].strip()
    elif ":" in last_message:  # format: Name: Message
        message_text = last_message.split(":", 1)[-1].strip()
    else:
        message_text = last_message.strip()

    # skip if we've already replied to this message
    if message_text == last_seen_message:
        time.sleep(1)
        continue

    # update last_seen_message to prevent duplicate replies
    last_seen_message = message_text
    print("New message detected:", message_text)

    # generate ai reply
    reply = askAI(message_text)
    if not reply:  # skip if ai fails
        print("AI did not generate a reply. Skipping...")
        time.sleep(1)
        continue

    print("AI reply:", reply)

    # send reply to whatsApp
    pyautogui.click(chat_input_x, chat_input_y, clicks=2)  # focus input box
    pyperclip.copy(reply)  # copy ai reply
    pyautogui.hotkey("ctrl", "v")  # paste reply
    pyautogui.press("enter")  # send message
    print("Reply sent successfully!")

    # short pause before checking again
    time.sleep(1)
