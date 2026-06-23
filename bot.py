from telegram.ext import Application, MessageHandler, filters

TOKEN = "8633859801:AAFQBtTZfaHeBETMz6JYDgbIDfqIMB0XCos"

async def reply(update, context):
    await update.message.reply_text("𝐓𝐫𝐘 𝐌𝐚𝐀 𝐌𝐞𝐑𝐢 𝐅𝐚𝐍 𝐂𝐚𝐓𝐜𝐇 𝐌𝐞 𝐈𝐟 𝐘𝐨𝐔 𝐂𝐚𝐍 💔😍🦶🏻")

app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

app.run_polling()
