"""
views/ai_assistant.py
Asistente IA — chat de ciberseguridad (vista de demostración).

IMPORTANTE: esta vista es solo la interfaz. Todavía no está conectada a ningún
modelo de IA; las respuestas son textos predefinidos. Para conectarla basta con
reemplazar `_reply_for()` por una llamada real al modelo.

Leyes UX aplicadas:
  - Ley de Jakob: formato de chat familiar (burbujas, avatar, entrada abajo).
  - Ley de Hick: solo 3 preguntas sugeridas para empezar, sin abrumar.
  - Ley de Fitts: botones de sugerencia y "Enviar" grandes y fáciles de alcanzar.
"""

import html as _html

import streamlit as st
import streamlit.components.v1 as components


_GREETING = (
    "Hola, soy tu asistente de ciberseguridad. Puedo ayudarte a entender qué tan "
    "seguras son tus contraseñas y qué hacer para mejorarlas. ¿Por dónde empezamos?"
)

# Preguntas sugeridas → respuestas predefinidas (Hick: solo 3)
_SUGGESTIONS = {
    "¿Cómo creo una contraseña segura?": (
        "Usa 16 o más caracteres e incluye mayúsculas, minúsculas, números y símbolos. "
        "Evita palabras comunes y no repitas el mismo carácter varias veces seguidas. "
        "Puedes generar una aleatoria desde el Panel principal o fortalecer una tuya "
        "con el Transformador."
    ),
    "¿Qué hago con mis contraseñas inseguras?": (
        "Cámbialas primero en el sitio original por una clave nueva y única para cada "
        "cuenta, y luego actualízala aquí. En el Panel principal puedes ver cuáles "
        "tienen un puntaje bajo (menos de 40/100) y empezar por esas."
    ),
    "¿Qué es Ghost Access?": (
        "Es la sección que detecta cuentas sin actividad en 180 días o más (unos 6 "
        "meses). Las cuentas olvidadas son una puerta trasera: si su contraseña se "
        "filtra, nadie lo nota. Ahí puedes revocarlas o eliminarlas."
    ),
}

_FALLBACK = (
    "Gracias por tu mensaje. Esta es una vista de demostración: todavía no estoy "
    "conectado a un modelo de IA, así que no puedo responder preguntas libres. "
    "Prueba con una de las preguntas sugeridas."
)

_CSS = """
<style>
.ek-chat { display:flex; flex-direction:column; gap:14px; padding:6px 4px; }
.ek-chat .ek-row { display:flex; gap:10px; align-items:flex-end; }
.ek-chat .ek-row.user { flex-direction:row-reverse; }
.ek-chat .ek-avatar {
  width:32px; height:32px; border-radius:50%; flex-shrink:0;
  display:flex; align-items:center; justify-content:center;
  font-size:11px; font-weight:700;
  background:var(--signal-bg); border:1px solid var(--border);
}
.ek-chat .ek-bubble {
  max-width:74%; padding:10px 14px; border-radius:16px;
  font-size:14px; line-height:1.55; border:1px solid var(--border);
  word-wrap:break-word; overflow-wrap:anywhere;
}
/* !important + selectores específicos: en modo claro hay una regla global
   que fuerza el color de div/span, y aquí necesitamos colores propios */
.ek-chat .ek-row.assistant .ek-avatar { color:var(--signal) !important; }
.ek-chat .ek-row.user .ek-avatar {
  background:var(--surface-2); color:var(--ink-2) !important;
}
.ek-chat .ek-row.assistant .ek-bubble {
  background:var(--surface); color:var(--ink) !important;
  border-bottom-left-radius:4px;
}
.ek-chat .ek-row.user .ek-bubble {
  background:var(--signal); border-color:var(--signal);
  color:#ffffff !important; border-bottom-right-radius:4px;
}
</style>
"""


def _init_state():
    if "ai_messages" not in st.session_state:
        st.session_state.ai_messages = [{"role": "assistant", "content": _GREETING}]
    if "ai_input" not in st.session_state:
        st.session_state.ai_input = ""


def _reply_for(question: str) -> str:
    """Respuesta predefinida. Reemplazar aquí por una llamada real al modelo de IA."""
    return _SUGGESTIONS.get(question, _FALLBACK)


def _push(question: str):
    st.session_state.ai_messages.append({"role": "user", "content": question})
    st.session_state.ai_messages.append(
        {"role": "assistant", "content": _reply_for(question)}
    )


def _send():
    """Callback del campo de texto / botón Enviar."""
    text = str(st.session_state.get("ai_input", "")).strip()
    if text:
        _push(text)
    st.session_state.ai_input = ""


def _ask(question: str):
    """Callback de las preguntas sugeridas."""
    _push(question)


def _clear():
    st.session_state.ai_messages = [{"role": "assistant", "content": _GREETING}]


def _messages_html(messages: list) -> str:
    rows = []
    for m in messages:
        role = "user" if m["role"] == "user" else "assistant"
        avatar = "Tú" if role == "user" else "IA"
        text = _html.escape(str(m["content"])).replace("\n", "<br>")
        rows.append(
            f'<div class="ek-row {role}">'
            f'<div class="ek-avatar">{avatar}</div>'
            f'<div class="ek-bubble">{text}</div>'
            f"</div>"
        )
    return f'<div class="ek-chat">{"".join(rows)}<div class="ek-chat-end"></div></div>'


def render(master_password: str = ""):
    _init_state()

    st.title("Asistente IA")
    st.caption("Pregunta sobre ciberseguridad y cómo proteger tus contraseñas.")
    st.info(
        "Vista de demostración: el asistente aún no está conectado a un modelo de IA, "
        "por eso responde con textos predefinidos."
    )

    # ── Conversación (ventana con scroll) ──────────────────────────────────────
    st.markdown(_CSS, unsafe_allow_html=True)
    with st.container(height=420, border=True):
        st.markdown(_messages_html(st.session_state.ai_messages), unsafe_allow_html=True)

    # Con más de un mensaje, baja la ventana hasta el último
    if len(st.session_state.ai_messages) > 1:
        components.html(
            """<script>
            setTimeout(function () {
              var a = window.parent.document.querySelectorAll('.ek-chat-end');
              if (a.length) a[a.length - 1].scrollIntoView({block: 'nearest'});
            }, 150);
            </script>""",
            height=0,
        )

    # ── Preguntas sugeridas (Hick: 3 opciones) ─────────────────────────────────
    cols = st.columns(len(_SUGGESTIONS))
    for col, question in zip(cols, _SUGGESTIONS):
        with col:
            st.button(question, key=f"ai_sug_{question}", use_container_width=True,
                      on_click=_ask, args=(question,))

    # ── Entrada de mensaje ─────────────────────────────────────────────────────
    c_in, c_send = st.columns([6, 1])
    with c_in:
        st.text_input(
            "Mensaje",
            key="ai_input",
            placeholder="Escribe tu pregunta sobre ciberseguridad…",
            label_visibility="collapsed",
            on_change=_send,
        )
    with c_send:
        st.button("Enviar", type="primary", use_container_width=True,
                  key="ai_send", on_click=_send)

    st.button("Limpiar conversación", key="ai_clear", on_click=_clear)
