import pyautogui
import time
import pyperclip
import requests

# API details from main.py
API_KEY = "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"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "openai/gpt-3.5-turbo"

def is_last_message_from_sender(chat_log, sender_name="Tayyab Tahir"):
    messages = chat_log.strip().split("/2026] ")[-1]
    return sender_name in messages

# Open WhatsApp
pyautogui.click(989, 1045)
time.sleep(1)

while True:
    time.sleep(5)
    # Select and copy chat history
    pyautogui.moveTo(966, 252)
    pyautogui.dragTo(1734, 920, duration=2.0, button='left')
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(2)
    pyautogui.click(929, 346)
    
    chat_history = pyperclip.paste()
    print(chat_history)
    
    if is_last_message_from_sender(chat_history):
        # Generate reply using OpenRouter
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}",
        }
        payload = {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": "You are Tayab, a Pakistani coder who speaks Urdu and English. Respond appropriately to chat history."},
                {"role": "user", "content": chat_history}
            ]
        }
        
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload)
        reply = response.json()["choices"][0]["message"]["content"]
        
        # Paste and send reply
        pyperclip.copy(reply)
        pyautogui.click(1411, 966)
        time.sleep(1)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)
        pyautogui.press('enter')