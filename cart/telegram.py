
import requests
from django.conf import settings

def send_telegram_message(message):
    url = f'https://api.telegram.org/bot{'7724696774:AAGF8jnpLHq6bO4_uup-xZ4GceMynjsdLyQ'}/sendMessage'
    data = {
        'chat_id': settings.TELEGRAM_CHAT_ID,
        'text': message,
        'parse_mode': 'HTML'
    }
    response = requests.post(url, data=data)
    print("DEBUG: Ответ Telegram =", response.text)  # можешь временно оставить
    return response.ok  # <-- ВАЖНО

