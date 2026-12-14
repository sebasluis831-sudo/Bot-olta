import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    botones = [
        [InlineKeyboardButton("👤 Soy Usuario", callback_data="usuario")],
        [InlineKeyboardButton("🔑 Soy Admin", callback_data="admin")],
    ]
    await update.message.reply_text(
        "Hola! Soy el bot de Sebas 🤖\nElegí una opción:",
        reply_markup=InlineKeyboardMarkup(botones)
    )

async def botones_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "usuario":
        await query.edit_message_text("Sos usuario. Acá después van los servicios.")
    else:
        await query.edit_message_text("Menú Admin 🔑\n1. Ver usuarios\n2. Configuración\n3. Estadísticas")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(botones_click))
print("Bot andando...")
app.run_polling()
