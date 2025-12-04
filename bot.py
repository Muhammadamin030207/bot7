import telebot
from telebot import types
import yt_dlp
import os
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

bot = telebot.TeleBot("7346037442:AAHfJRiAmKPlp5_Q_r_65P6QefbzTNMzkdQ")

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def video_keyboard():
    kb = InlineKeyboardMarkup() 
    kb.add(
        InlineKeyboardButton("📥 Saqlash", callback_data="save"),
        InlineKeyboardButton("🗑 O‘chirish", callback_data="delete")
    )
    return kb


@bot.callback_query_handler(func=lambda call: True)
def callback_buttons(call):
    if call.data == "save":
        file_id = call.message.video.file_id
        bot.send_video(call.from_user.id, file_id, caption="📥 Saqlangan video")
        bot.answer_callback_query(call.id, "✔ Saved Messages ga yuborildi!")

    elif call.data == "delete":
        bot.delete_message(call.message.chat.id, call.message.message_id)
        bot.answer_callback_query(call.id, "🗑 O‘chirildi!")


@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg, "📥 Instagram / YouTube / TikTok / Facebook link yuboring.")


@bot.message_handler(func=lambda m: True)
def download_all(msg):
    url = msg.text.strip()

    try:
        # ---------- Video -------------
        ydl_video = {
            "format": "best",
            "outtmpl": f"{DOWNLOAD_DIR}/video.%(ext)s",
            "noplaylist": True,
        }

        # ---------- Audio -------------
        ydl_audio = {
            "format": "bestaudio[ext=m4a]/bestaudio/best",
            "outtmpl": f"{DOWNLOAD_DIR}/audio.%(ext)s",
            "noplaylist": True,
        }

        # VIDEO YUKLASH
        with yt_dlp.YoutubeDL(ydl_video) as ydl:
            ydl.download([url])

        # AUDIO YUKLASH
        with yt_dlp.YoutubeDL(ydl_audio) as ydl:
            ydl.download([url])

        # JOʻNATISH
        for f in os.listdir(DOWNLOAD_DIR):
            if f.startswith("video") and f.endswith((".mp4", ".webm", ".mkv")):
                bot.send_video(
                    msg.chat.id,
                    open(f"{DOWNLOAD_DIR}/{f}", "rb"),
                    caption="📽️ Video yuklandi!",
                    reply_markup=video_keyboard()
                )

            if f.startswith("audio") and f.endswith(".m4a"):
                bot.send_audio(msg.chat.id, open(f"{DOWNLOAD_DIR}/{f}", "rb"))

    except Exception as e:
        print("XATOLIK:", e)
        bot.reply_to(msg, "❌ Yuklab bo‘lmadi!")

    # Tozalash
    for f in os.listdir(DOWNLOAD_DIR):
        try: os.remove(f"{DOWNLOAD_DIR}/{f}")
        except: pass


bot.polling(none_stop=True)
print("Bot ishga tushdi!")
