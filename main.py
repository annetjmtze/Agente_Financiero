import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

from processing import process_text_message

# Construir la ruta al archivo .env
dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=dotenv_path)
TOKEN = os.getenv("TELEGRAM_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responde al comando /start"""
    await update.message.reply_text(
        "¡Hola! Soy tu mini-agente financiero.\n\n"
        "Envíame tus gastos en un solo mensaje, por ejemplo:\n"
        "OXXO 45, Uber 120, comida 380"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja los mensajes de texto normales"""
    message_text = update.message.text
    print(f"Recibido mensaje: {message_text}")

    try:
        # 1. Llama a la lógica de procesamiento
        analysis_response = process_text_message(message_text)
        # 2. Envía el resultado al usuario
        await update.message.reply_text(analysis_response, parse_mode='Markdown')
    except Exception as e:
        print(f"Error al procesar el mensaje: {e}")
        await update.message.reply_text(
            "Lo siento, ocurrió un error inesperado al procesar tu mensaje."
        )

def main():
    """Inicia el bot"""
    print("Iniciando el bot...")
    
    # Verificación de seguridad: Asegurarse de que el token se cargó correctamente.
    if not TOKEN:
        print("Error: No se encontró el TELEGRAM_TOKEN. Asegúrate de que tu archivo .env es correcto.")
        return

    # Crear la aplicación con tu token
    app = Application.builder().token(TOKEN).build()

    # Añadir los "manejadores" de comandos y mensajes
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Mantener el bot corriendo
    print("Bot en ejecución. Presiona Ctrl+C para detener.")
    app.run_polling(poll_interval=1.0)

if __name__ == '__main__':
    main()