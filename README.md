# 🛡️ Camino Seguro — AI Commercial Assistant

> **Asistente virtual de atención comercial desarrollado con Python, Telegram y Ollama.**

Sistema de atención automatizada en tiempo real para **Camino Seguro**, empresa especializada en la comercialización de **extintores, botiquines, kits de carretera y artículos de seguridad vial**.

El proyecto utiliza **LLMs ejecutados localmente mediante Ollama**, permitiendo procesar las conversaciones sin depender de APIs externas de IA de pago.

---

## ✨ Características

| Funcionalidad               | Descripción                                     |
| --------------------------- | ----------------------------------------------- |
| 🧠 **IA Local**             | Llama 3.2 3B ejecutado mediante Ollama          |
| 💬 **Telegram**             | Atención comercial en tiempo real               |
| ⏱️ **Message Buffer**       | Agrupa mensajes enviados rápidamente            |
| ⚡ **Respuesta asíncrona**   | El bot responde sin bloquear la conversación    |
| 💰 **$0 por token**         | Sin costos de APIs externas de IA               |
| 🔒 **Procesamiento local**  | Los datos pueden permanecer en el entorno local |
| 🛒 **Asistencia comercial** | Productos, precios, dudas y cotizaciones        |

---

## 🏗️ Arquitectura

```text
                    ┌──────────────────────┐
                    │       CLIENTE        │
                    │      Telegram        │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Telegram Bot      │
                    │ python-telegram-bot  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Message Buffer    │
                    │      Debounce 7s     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      Ollama          │
                    │    Llama 3.2 3B      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Respuesta IA       │
                    │  Atención Comercial  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │       CLIENTE        │
                    └──────────────────────┘
```

---

## 🧠 Inteligencia Artificial

El bot utiliza:

```text
Model: llama3.2:3b
Runtime: Ollama
Inference: Local
```

El modelo está configurado mediante un **System Prompt especializado en ventas**, permitiéndole:

* Resolver preguntas sobre productos.
* Proporcionar información del catálogo.
* Realizar cotizaciones rápidas.
* Mantener un tono comercial.
* Responder preguntas frecuentes.
* Procesar conversaciones de forma contextual.

### 💬 Ejemplo

```text
Cliente:
Hola, necesito una recarga

Cliente:
De extintor

Cliente:
De 5 libras

        ↓
     BUFFER
      7 SEC
        ↓

IA:
¡Claro! La recarga de un extintor de 5 lbs
tiene un valor de $15.000.
```

El sistema evita realizar tres consultas independientes a la IA y convierte los mensajes fragmentados en **una única consulta estructurada**.

---

# ⚡ Message Buffer & Debounce

Uno de los componentes principales del proyecto es el sistema de agrupamiento de mensajes.

Cuando un usuario envía varios mensajes consecutivos:

```text
"Hola"
"Quiero saber"
"cuánto cuesta"
"un extintor"
```

El bot no procesa cada mensaje individualmente.

En su lugar:

```text
Mensaje 1 ─┐
Mensaje 2 ─┤
Mensaje 3 ─┼──► Buffer ──► Espera 7s ──► IA
Mensaje 4 ─┘
```

Esto permite:

* Reducir llamadas innecesarias al modelo.
* Mejorar la comprensión del contexto.
* Evitar respuestas interrumpidas.
* Proporcionar una experiencia más natural.

---

# 💭 Experiencia de Usuario

Mientras Ollama genera la respuesta, el bot proporciona feedback inmediato:

```text
Cliente
   │
   ▼
"¿Cuánto cuesta un botiquín?"
   │
   ▼
Bot
"💭 Pensando..."
   │
   ▼
Ollama procesa
   │
   ▼
Respuesta generada
   │
   ▼
"El botiquín tiene un valor de..."
```

Esto evita que el usuario perciba que el bot dejó de responder mientras el modelo está procesando la solicitud.

---

# 🛠️ Stack Tecnológico

| Tecnología                | Uso                     |
| ------------------------- | ----------------------- |
| 🐍 **Python 3.10+**       | Lenguaje principal      |
| 🤖 **Llama 3.2 3B**       | Modelo de lenguaje      |
| 🦙 **Ollama**             | Ejecución local del LLM |
| 📱 **Telegram**           | Canal de comunicación   |
| ⚡ **python-telegram-bot** | Framework para Telegram |
| 🔄 **asyncio**            | Procesamiento asíncrono |
| 🐧 **Ubuntu Linux**       | Entorno de desarrollo   |

---

# 🚀 Instalación

## 1. Instalar Ollama

Descarga e instala Ollama desde:

https://ollama.com/

Después descarga el modelo:

```bash
ollama run llama3.2:3b
```

Comprueba que el modelo esté disponible:

```bash
ollama list
```

---

## 2. Clonar el repositorio

```bash
git clone https://github.com/miguerg334-afk/bot-telegram-ollama.git

cd bot-telegram-ollama
```

---

## 3. Crear entorno virtual

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 4. Instalar dependencias

```bash
pip install python-telegram-bot ollama
```

---

# 🔐 Configuración

El bot necesita un **Token de Telegram** proporcionado por `@BotFather`.

Puedes establecerlo como variable de entorno:

```bash
export TELEGRAM_TOKEN="TU_TOKEN_DE_TELEGRAM"
```

> ⚠️ **Nunca publiques tu token de Telegram directamente en GitHub.**

Para una configuración más segura en producción, se recomienda utilizar variables de entorno o un archivo `.env` excluido mediante `.gitignore`.

---

# ▶️ Ejecutar

Con Ollama ejecutándose y el entorno virtual activado:

```bash
python bot.py
```

El bot estará listo para recibir mensajes desde Telegram.

---

# 📱 Migración a WhatsApp Business

La arquitectura del proyecto está pensada para evolucionar posteriormente hacia **WhatsApp Business mediante YCloud**.

La principal diferencia será pasar de:

```text
Telegram
   │
   ▼
Polling
   │
   ▼
Python Bot
```

a una arquitectura basada en **Webhooks**:

```text
┌──────────────────────┐
│       CLIENTE        │
│      WhatsApp        │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   YCloud WhatsApp    │
│        API           │
└──────────┬───────────┘
           │
           │ HTTP POST
           ▼
┌────────────────────────────────┐
│          FastAPI               │
│                                │
│  ┌──────────────────────────┐  │
│  │      Message Buffer      │  │
│  │       Redis / 7s          │  │
│  └────────────┬─────────────┘  │
│               │                │
│               ▼                │
│        Ollama / Cloud AI       │
└───────────────┬────────────────┘
                │
                ▼
┌──────────────────────────────┐
│      YCloud Send Message     │
│             API              │
└──────────────┬───────────────┘
               │
               ▼
          📱 WhatsApp
```

### 🔄 Cambios previstos

**1. FastAPI**

Se reemplazará el polling de Telegram por un servidor HTTP capaz de recibir eventos:

```http
POST /webhook
```

**2. Redis**

El buffer local:

```python
buffer_usuario
```

será reemplazado por **Redis**, permitiendo manejar múltiples usuarios y escalar el sistema.

**3. YCloud API**

Las respuestas generadas por la IA serán enviadas mediante la API de WhatsApp Business.

```text
YCloud
   │
   └──► WhatsApp Business API
```

---

# 📈 Roadmap

### Telegram

* [x] 🤖 Integración con Llama 3.2 3B
* [x] 🧠 System Prompt especializado
* [x] 💬 Bot de atención comercial
* [x] ⏱️ Buffer de mensajes
* [x] ⚡ Debounce de 7 segundos
* [x] 💭 Indicador de procesamiento
* [x] 🔄 Procesamiento asíncrono

### WhatsApp Business

* [ ] 🚀 Servidor FastAPI
* [ ] 🔗 Webhooks de YCloud
* [ ] 🗄️ Redis para buffer distribuido
* [ ] 📱 Integración con WhatsApp Business
* [ ] 🎙️ Transcripción de notas de voz con Whisper
* [ ] 🗃️ Base de datos MySQL
* [ ] 📦 Consulta dinámica de inventario
* [ ] 💰 Consulta dinámica de precios

---

# 🔮 Visión del Proyecto

El objetivo es evolucionar este prototipo desde un bot básico de Telegram hacia un **agente comercial omnicanal**, capaz de atender clientes, consultar información empresarial y automatizar procesos de ventas.

```text
                  ┌─────────────────────┐
                  │    CLIENTE          │
                  └──────────┬──────────┘
                             │
               ┌─────────────┴─────────────┐
               │                           │
               ▼                           ▼
          📱 WhatsApp                  ✈️ Telegram
               │                           │
               └─────────────┬─────────────┘
                             ▼
                    🤖 AI SALES AGENT
                             │
                ┌────────────┼────────────┐
                ▼            ▼            ▼
             🧠 LLM       🗄️ DB       📦 Stock
                │            │            │
                └────────────┼────────────┘
                             ▼
                       💰 VENTAS
```

---

## 👨‍💻 Autor

**Miguel Ángel Guerrero Rodríguez**

Proyecto desarrollado como prototipo de **IA + automatización comercial**.

---

## 📄 Licencia

Este proyecto es de carácter educativo y experimental.

---

<div align="center">

**🛡️ Camino Seguro × AI Automation**

*Automatizando la atención comercial con inteligencia artificial.*

</div>
