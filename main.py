import requests
from bs4 import BeautifulSoup
import os
from telegram import Bot

# Telegram bilgileri (GitHub Secrets'tan gelecek)
TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

bot = Bot(token=TOKEN)

# ⚠️ ŞİMDİLİK TEST İÇİN
URL = "https://www.example.com"

def fiyat_kontrol():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    r = requests.get(URL, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    # TEST MESAJI
    bot.send_message(
        chat_id=CHAT_ID,
        text="✅ Fiyat takip botu çalışıyor!"
    )

if _name_ == "_main_":
    fiyat_kontrol()
