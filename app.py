from flask import Flask, request
from telegram import Bot, Update
from telegram.ext import Dispatcher, CommandHandler, MessageHandler, Filters

TOKEN = "8278544169:AAFJL-55VjYu9Vo9bbRepHrd-fwfpxibvBA"
bot = Bot(token=TOKEN)

app = Flask(__name__)

# Dispatcher to register handlers
dispatcher = Dispatcher(bot, None, workers=0)

# Handlers
def start(update, context):
    update.message.reply_text("Hello! ✅ Your bot is running with Flask + Webhook")

def echo(update, context):
    update.message.reply_text(f"You said: {update.message.text}")

# Add handlers
dispatcher.add_handler(CommandHandler("start", start))
dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, echo))


# Webhook endpoint
@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), bot)
    dispatcher.process_update(update)
    return "ok", 200


@app.route("/")
def index():
    return "Bot is running!", 200


if __name__ == "__main__":
    app.run(port=5000, debug=True)
