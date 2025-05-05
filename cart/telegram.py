
import requests
from django.conf import settings

def send_telegram_message(message):
    url = f'https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage'
    data = {
        'chat_id': settings.TELEGRAM_CHAT_ID,
        'text': message,
        'parse_mode': 'HTML'
    }
    response = requests.post(url, data=data)
    print("DEBUG: Ответ Telegram =", response.text)  # можешь временно оставить
    return response.ok  # <-- ВАЖНО


# from django.conf import settings
# import requests

# def send_telegram_message(message):
#     url = f'https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage'
#     data = {
#         'chat_id': settings.TELEGRAM_CHAT_ID,
#         'text': message,
#         'parse_mode': 'HTML'
#     }
#     response = requests.post(url, data=data)
#     return response.ok