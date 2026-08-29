# 🛡️ Bot de Atención Comercial con IA (Telegram + Ollama)

Este proyecto es un prototipo funcional de asistente virtual en tiempo real para **Camino Seguro**, enfocado en la atención al cliente y ventas de equipos de seguridad vial (extintores, botiquines, kits de carretera y recargas). 

El sistema ejecuta modelos de lenguaje locales (LLMs) mediante **Ollama**, lo que garantiza **privacidad total de datos y costo cero por token de inferencia**.

---

## ✨ Características Principales

* **Modelo Local (Ollama - Llama 3.2:3b):** Configurado con un *system prompt* especializado en atención comercial rápida, ofreciendo cotizaciones e información sobre productos de seguridad vial.
* **Buffer de Mensajes Asíncrono (Debounce Pattern):** Implementación de una ventana de espera de 7 segundos (`asyncio`) para agrupar múltiples fragmentos de texto enviados consecutivamente por el usuario en una sola consulta estructurada para la IA.
* **Resiliencia de Red:** Manejo explícito de tiempos de espera de conexión (`HTTPXRequest`) para evitar desconexiones de socket frente a fluctuaciones de red.
* **Respuesta en Dos Tiempos:** Notificación inmediata de *"Pensando..."* mientras el modelo genera la respuesta en segundo plano, mejorando la experiencia de usuario (UX).

---

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3.10+
* **Framework Bot:** `python-telegram-bot` (Async API)
* **Motor de IA:** Ollama (`llama3.2:3b`)
* **Sistema Operativo:** Linux Ubuntu

---

## 🚀 Instalación y Configuración

### 1. Prerrequisitos
Tener instalado [Ollama](https://ollama.com/) en tu sistema y descargar el modelo:
```bash
ollama run llama3.2:3b
