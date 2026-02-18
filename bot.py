import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8548702019:AAEXPwfZBGWkN-_dz61gyzB2MOU55xFEKo8"
SHEET_ID = "1AqGP6LEaTJ09_2MRDNFKGNXs0sAGzRDYsps22kgQTPc"

def obtener_respuestas():
    url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv"
    data = requests.get(url).text.splitlines()

    respuestas = {}

    for fila in data[1:]:
        partes = fila.split(",")
        if len(partes) >= 2:
            respuestas[partes[0].lower()] = partes[1]

    return respuestas


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hola 👋 Soy el bot de soporte. Escribe tu duda.")


async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.lower()
    respuestas = obtener_respuestas()

    for palabra in respuestas:
        if palabra in texto:
            await update.message.reply_text(respuestas[palabra])
            return

    await update.message.reply_text("No encontré esa info. Te paso con soporte humano.")


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))

print("Bot conectado a Google Sheets...")
app.run_polling()

