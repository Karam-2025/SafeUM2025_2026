import os
import aiohttp
from aiohttp import web
from telegram import Bot, Update

# Your Telegram bot token
TOKEN = "7152413717:AAF50XX7nVK46RMdzm5UMhXsv7Re4bCLUJ8"
CHAT_ID = 6003949552

bot = Bot(token=TOKEN)
messages = []

async def handle_update(request):
    global messages
    data = await request.json()
    update = Update.de_json(data, bot)
    
    if update.message and update.message.chat_id == CHAT_ID:
        messages.append(update.message.text)
        if len(messages) > 100:
            messages = messages[-100:]
        print(f"New message from bot: {update.message.text}")
    
    return web.Response(text="OK")

async def get_messages(request):
    return web.json_response(messages)

app = web.Application()
app.router.add_post('/webhook', handle_update)
app.router.add_get('/api/messages', get_messages)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    web.run_app(app, port=port)
