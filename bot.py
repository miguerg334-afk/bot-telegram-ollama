import logging
import asyncio
from typing import Dict, List
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from telegram.request import HTTPXRequest
import ollama

# Configuración del log
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# REEMPLAZA CON TU TOKEN DE BOTFATHER
TELEGRAM_TOKEN = "pensaste que dejaria mi token?"

# Modelo local
MODEL_NAME = "llama3.2:3b"

# Tiempo de espera en segundos para agrupar mensajes (Debounce)
TIEMPO_BUFFER = 7.0

# Estructuras para almacenar los mensajes temporales y las tareas de cada usuario
buffer_usuario: Dict[int, List[str]] = {}
tareas_usuario: Dict[int, asyncio.Task] = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Mensaje de bienvenida"""
    await update.message.reply_text(
        "¡Hola! Bienvenido a camino seguro"
    )

async def procesar_buffer_y_responder(user_id: int, chat_id: int, context: ContextTypes.DEFAULT_TYPE):
    """Se ejecuta cuando el usuario deja de escribir por N segundos"""
    await asyncio.sleep(TIEMPO_BUFFER)

    # Extraer y limpiar los mensajes acumulados del usuario
    mensajes = buffer_usuario.pop(user_id, [])
    tareas_usuario.pop(user_id, None)

    if not mensajes:
        return

    # Unir todos los fragmentos en una sola pregunta
    texto_completo = "\n".join(mensajes)

    mensaje_espera = await context.bot.send_message(
        chat_id=chat_id,
        text="Pensando..."
    )

    try:
        respuesta = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    'role': 'system', 
                    'content': 'eres un vendedor de una empresa que vende extintores, kits de carretera, botiquines conos entre otras cosas de seguridad vial. una recarga de extintor de 5 libras cuesta 15.000, responde corto y consiso'
                },
                {
                    'role': 'user', 
                    'content': texto_completo
                }
            ]
        )
        
        texto_ia = respuesta['message']['content']

        await context.bot.edit_message_text(
            chat_id=chat_id,
            message_id=mensaje_espera.message_id,
            text=texto_ia
        )

    except Exception as e:
        logging.error(f"Error con Ollama: {e}")
        await context.bot.edit_message_text(
            chat_id=chat_id,
            message_id=mensaje_espera.message_id,
            text="Hubo un detalle procesando tu solicitud. Por favor intenta de nuevo."
        )

async def recibir_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Acumula los mensajes y reinicia el temporizador de espera"""
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id
    texto = update.message.text

    # Guardar mensaje en la lista del usuario
    if user_id not in buffer_usuario:
        buffer_usuario[user_id] = []
    buffer_usuario[user_id].append(texto)

    # Cancelar el temporizador anterior si el usuario volvió a escribir antes de que pasara el tiempo
    if user_id in tareas_usuario:
        tareas_usuario[user_id].cancel()

    # Crear una nueva tarea de espera para este usuario
    tarea = asyncio.create_task(
        procesar_buffer_y_responder(user_id, chat_id, context)
    )
    tareas_usuario[user_id] = tarea

if __name__ == '__main__':
    request_kwargs = HTTPXRequest(
        connect_timeout=30.0,
        read_timeout=30.0,
        write_timeout=30.0,
        pool_timeout=30.0
    )

    app = (
        ApplicationBuilder()
        .token(TELEGRAM_TOKEN)
        .request(request_kwargs)
        .build()
    )

    # Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), recibir_mensaje))

    print("Bot con Buffer de mensajes encendido y listo...")
    app.run_polling()