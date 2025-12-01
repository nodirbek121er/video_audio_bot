import telebot
import yt_dlp
import os

TOKEN = os.getenv("8456566766:AAHTbM2IStByo6iiS11iql7yP8YFbLmSNC8")
bot = telebot.TeleBot(TOKEN)

def download_video(url, audio=False):
    if audio:
        output = 'audio.mp3'
        format_option = 'bestaudio/best'
    else:
        output = 'video.mp4'
        format_option = 'mp4/bestaudio/best'

    ydl_opts = {
        'outtmpl': output,
        'format': format_option,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return output


@bot.message_handler(commands=['audio'])
def send_audio(message):
    parts = message.text.split(" ", 1)
    if len(parts) == 2:
        url = parts[1]
        bot.reply_to(message, "🎵 Audio yuklanmoqda...")
        try:
            file = download_video(url, audio=True)
            bot.send_audio(message.chat.id, open(file, 'rb'))
            os.remove(file)
        except:
            bot.reply_to(message, "❌ Audio chiqarib bo'lmadi.")
    else:
        bot.reply_to(message, "ℹ️ Foydalanish: /audio LINK")


@bot.message_handler(func=lambda message: True)
def handle_all(message):
    url = message.text
    if "http" in url:
        bot.reply_to(message, "⏳ Video yuklanmoqda...")
        try:
            file = download_video(url)
            bot.send_video(message.chat.id, open(file, 'rb'))
            os.remove(file)
        except:
            bot.reply_to(message, "❌ Videoni yuklab bo'lmadi.")
    else:
        bot.reply_to(message, "Video yoki audio link yuboring.")

bot.polling()
