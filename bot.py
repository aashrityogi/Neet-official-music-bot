import os
from pyrogram import Client, filters
from pytgcalls import PyTgCalls
from pytgcalls.types import AudioPiped
from yt_dlp import YoutubeDL

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")

app = Client("music-bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
call = PyTgCalls(app)

ydl_opts = {"format": "bestaudio/best"}

@app.on_message(filters.command("play") & filters.group)
async def play(_, message):
    if len(message.command) < 2:
        await message.reply("Usage: /play song name or link")
        return
    
    query = " ".join(message.command[1:])
    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(query, download=False)
        url = info["url"]

    await call.join_group_call(
        message.chat.id,
        AudioPiped(url),
    )
    await message.reply(f"🎶 Playing: {info['title']}")

@app.on_message(filters.command("stop") & filters.group)
async def stop(_, message):
    await call.leave_group_call(message.chat.id)
    await message.reply("⏹️ Stopped")

call.start()
app.run()
