import requests

BOT_TOKEN = "8071059495:AAF8FXsOqv6kzlhutTiLr1qrNGJuzNi-uAM"
WEBHOOK_URL = "https://adeboye0421.pythonanywhere.com/webhook"

response = requests.get(
    f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook?url={WEBHOOK_URL}"
)
print(response.json())