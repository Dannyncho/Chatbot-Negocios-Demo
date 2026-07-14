import streamlit as st
import json
import os
import re
import time

st.set_page_config(page_title="Demo Chatbot IA para Negocios", page_icon="💬", layout="centered")

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.json")


def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_config(config):
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)


def find_reply(user_text: str, config: dict) -> str:
    text = user_text.lower()
    for faq in config["faqs"]:
        for keyword in faq["keywords"]:
            if re.search(r"\b" + re.escape(keyword.lower()) + r"\b", text):
                return faq["answer"]
    return config["fallback_answer"]


def main():
    config = load_config()

    # --- Sidebar: personalizacion del negocio (para el pitch en vivo) ---
    with st.sidebar:
        st.header("⚙️ Personalizar demo")
        st.caption("Cambia estos datos en vivo frente al cliente para mostrarle su propio negocio.")

        config["business_name"] = st.text_input("Nombre del negocio", config["business_name"])
        config["greeting"] = st.text_area("Mensaje de bienvenida", config["greeting"], height=80)

        st.divider()
        st.subheader("Preguntas frecuentes")
        st.caption("Cada fila: palabras clave (separadas por coma) + respuesta.")

        for i, faq in enumerate(config["faqs"]):
            with st.expander(f"FAQ {i + 1}: {', '.join(faq['keywords'][:2])}"):
                keywords_str = st.text_input(
                    "Palabras clave", ", ".join(faq["keywords"]), key=f"kw_{i}"
                )
                answer = st.text_area("Respuesta", faq["answer"], key=f"ans_{i}", height=80)
                faq["keywords"] = [k.strip() for k in keywords_str.split(",") if k.strip()]
                faq["answer"] = answer

        config["fallback_answer"] = st.text_area(
            "Respuesta por defecto (si no reconoce la pregunta)",
            config["fallback_answer"],
            height=80,
        )

        col1, col2 = st.columns(2)
        with col1:
            if st.button("💾 Guardar cambios", use_container_width=True):
                save_config(config)
                st.success("Guardado")
        with col2:
            if st.button("🔄 Reiniciar chat", use_container_width=True):
                st.session_state.messages = []
                st.rerun()

    # --- Encabezado tipo WhatsApp ---
    st.markdown(
        f"""
        <div style="display:flex;align-items:center;gap:12px;padding:14px;
        background:#075E54;border-radius:12px 12px 0 0;color:white;">
            <div style="width:40px;height:40px;border-radius:50%;background:#25D366;
            display:flex;align-items:center;justify-content:center;font-size:20px;">💬</div>
            <div>
                <div style="font-weight:600;">{config['business_name']}</div>
                <div style="font-size:12px;opacity:0.85;">En línea · Asistente IA</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --- Estado del chat ---
    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "assistant", "content": config["greeting"]}]

    chat_container = st.container(height=380, border=True)
    with chat_container:
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"], avatar="🤖" if msg["role"] == "assistant" else "🧑"):
                st.write(msg["content"])

    # --- Preguntas rapidas ---
    st.caption("Prueba con un clic:")
    quick_cols = st.columns(len(config["faqs"][:4]))
    for col, faq in zip(quick_cols, config["faqs"][:4]):
        label = faq["keywords"][0].capitalize()
        if col.button(label, use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": label})
            reply = find_reply(label, config)
            with st.spinner("Escribiendo..."):
                time.sleep(0.4)
            st.session_state.messages.append({"role": "assistant", "content": reply})
            st.rerun()

    # --- Input de chat ---
    user_input = st.chat_input("Escribe tu pregunta...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        reply = find_reply(user_input, config)
        with st.spinner("Escribiendo..."):
            time.sleep(0.4)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    st.divider()
    st.caption(
        "🔧 Demo construida con Claude — chatbot de atención al cliente con IA para pequeños negocios."
    )


if __name__ == "__main__":
    main()
