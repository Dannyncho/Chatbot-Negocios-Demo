# Demo Chatbot IA para Negocios

Prototipo de chatbot de atención al cliente (estilo WhatsApp) para mostrar a
pequeños negocios cómo la IA puede responder preguntas frecuentes de forma
automática, 24/7. Construido con Streamlit — mismo stack que TotoGol Familiar.

## Qué hace

- Simula una conversación de WhatsApp con un asistente virtual.
- Responde preguntas frecuentes (horarios, precios, citas, ubicación) usando
  coincidencia de palabras clave — sin necesidad de conectar una IA externa.
- Panel lateral para **personalizar en vivo** el nombre del negocio, el saludo
  y las preguntas/respuestas frente al cliente durante el pitch.
- Botones de preguntas rápidas para una demo fluida sin tener que escribir.

## Cómo correrlo en tu computadora

1. Instala Python 3.9 o superior (si no lo tienes).
2. Abre una terminal en esta carpeta y crea un entorno virtual (opcional pero
   recomendado):
   ```
   python -m venv venv
   source venv/bin/activate   # En Windows: venv\Scripts\activate
   ```
3. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```
4. Corre la app:
   ```
   streamlit run app.py
   ```
5. Se abrirá automáticamente en tu navegador (normalmente en
   `http://localhost:8501`).

## Cómo personalizarlo para un negocio específico

- Abre el panel lateral (ícono `>` arriba a la izquierda si está colapsado).
- Cambia el nombre del negocio, el mensaje de bienvenida y cada
  pregunta/respuesta.
- Presiona "Guardar cambios" para que quede grabado en `config.json` y lo
  tengas listo para la próxima vez.
- También puedes editar `config.json` directamente con cualquier editor de
  texto antes de abrir la app.

## Cómo compartirlo o dejarlo disponible en línea (gratis)

La forma más simple de tener un link público para enviar a tus clientes:

1. Sube esta carpeta a un repositorio de GitHub (igual que hiciste con
   TotoGol Familiar).
2. Ve a [streamlit.io/cloud](https://streamlit.io/cloud) e inicia sesión con
   tu cuenta de GitHub.
3. Selecciona "New app", elige el repositorio y el archivo `app.py`.
4. En unos minutos tendrás una URL pública (ej.
   `tuusuario-clinic-chatbot.streamlit.app`) que puedes enviar directamente
   por WhatsApp o LinkedIn a un cliente potencial.

## Siguiente paso natural

Esta es la demo conceptual (Opción 1). Si un negocio quiere el chatbot
conectado de verdad a su WhatsApp, el siguiente paso es integrar la
WhatsApp Business API (o un intermediario como Twilio) y conectar las
respuestas a un modelo de IA real en vez de a palabras clave fijas — eso es
un proyecto aparte, con alcance y tiempo distintos a este prototipo.
