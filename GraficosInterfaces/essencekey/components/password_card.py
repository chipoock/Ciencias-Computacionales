"""
components/password_card.py
Tarjeta reutilizable para mostrar una credencial en el dashboard.

Ley de Jakob: iconos familiares (candado, ojo, papelera).
Ley de Fitts: acciones principales son botones grandes y claros.
"""

import streamlit as st
import streamlit.components.v1 as components
from core.health_checker import evaluate


_PALETTE = {
    "insecure":   {"bg": "rgba(239,68,68,0.10)",  "border": "rgba(239,68,68,0.35)",   "text": "#fca5a5", "bar": "#ef4444"},
    "acceptable": {"bg": "rgba(245,158,11,0.10)", "border": "rgba(245,158,11,0.35)",  "text": "#fcd34d", "bar": "#f59e0b"},
    "strong":     {"bg": "rgba(52,211,153,0.08)", "border": "rgba(52,211,153,0.28)",  "text": "#6ee7b7", "bar": "#34d399"},
}

_LABEL = {"insecure": "Insegura", "acceptable": "Aceptable", "strong": "Fuerte"}


def render_card(row: dict, on_delete=None, on_revoke=None, on_restore=None) -> None:
    """
    Renderiza una tarjeta de credencial completa.

    Parámetros:
        row        : dict con campos del COLUMNS de storage (site, username, password, etc.)
        on_delete  : callback(cred_id) al pulsar Eliminar
        on_revoke  : callback(cred_id) al pulsar Revocar
        on_restore : callback(cred_id) al pulsar Restaurar (cuando active=False)
    """
    cred_id  = row.get("id", "")
    site     = row.get("site", "—")
    username = row.get("username", "—")
    password = row.get("password", "")
    category = row.get("category", "General")
    active   = str(row.get("active", "True")).lower() != "false"

    result   = evaluate(password)
    p        = _PALETTE[result.level]
    label    = _LABEL[result.level]
    bar_w    = result.score
    opacity  = "1" if active else "0.5"
    inactive_badge = "" if active else (
        "<span style='background:rgba(107,114,128,0.15);color:#9ba1a6;font-size:10px;"
        "font-weight:600;padding:2px 9px;border-radius:999px;"
        "text-transform:uppercase;letter-spacing:0.5px;'>Inactiva</span>"
    )
    # Dot indicator instead of emoji
    dot = f"<span style='display:inline-block;width:8px;height:8px;border-radius:50%;background:{p['bar']};margin-right:5px;vertical-align:middle'></span>"

    html = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8">
<style>
  *{{box-sizing:border-box;margin:0;padding:0}}
  body{{
    background:transparent;
    font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
    padding:2px
  }}
  .card{{
    background:{p['bg']};
    border:1px solid {p['border']};
    border-radius:18px;
    padding:14px 16px;
    opacity:{opacity};
    box-shadow:0 2px 8px rgba(0,0,0,0.15),0 0 2px rgba(0,0,0,0.08);
  }}
  .top{{display:flex;align-items:flex-start;justify-content:space-between;gap:8px}}
  .site{{font-size:15px;font-weight:600;color:{p['text']};margin-bottom:2px}}
  .user{{font-size:12px;color:{p['text']};opacity:0.7}}
  .cat{{
    font-size:11px;color:{p['text']};opacity:0.75;
    background:rgba(128,128,128,0.12);
    border:1px solid rgba(128,128,128,0.2);
    padding:2px 9px;border-radius:999px;
    white-space:nowrap;flex-shrink:0;
  }}
  .bar-bg{{background:rgba(128,128,128,0.12);border-radius:999px;height:4px;margin:10px 0 6px 0;overflow:hidden}}
  .bar-fill{{width:{bar_w}%;height:100%;background:{p['bar']};border-radius:999px}}
  .bottom{{display:flex;align-items:center;gap:6px}}
  .badge{{
    display:inline-flex;align-items:center;gap:4px;
    background:{p['bg']};
    border:1px solid {p['border']};
    border-radius:999px;padding:2px 9px;
    font-size:11px;font-weight:600;color:{p['text']};
  }}
</style>
</head>
<body>
  <div class="card">
    <div class="top">
      <div>
        <div class="site">{site}</div>
        <div class="user">{username}</div>
      </div>
      <span class="cat">{category}</span>
    </div>
    <div class="bar-bg"><div class="bar-fill"></div></div>
    <div class="bottom">
      <span class="badge">{dot}{label} &middot; {bar_w}/100</span>
      {inactive_badge}
    </div>
  </div>
</body>
</html>"""

    components.html(html, height=110, scrolling=False)

    # Acciones — Ley de Fitts: botones proporcionales a la importancia
    btn_cols = st.columns([2, 1, 1, 1])
    with btn_cols[0]:
        if active and on_revoke:
            if st.button("Revocar", key=f"revoke_{cred_id}", use_container_width=True):
                on_revoke(cred_id)
        elif not active and on_restore:
            if st.button("Restaurar", key=f"restore_{cred_id}", use_container_width=True):
                on_restore(cred_id)
    with btn_cols[1]:
        if "on_edit" in st.session_state.get("_card_callbacks", {}):
            pass  # manejado desde dashboard
        if st.button("Editar", key=f"edit_{cred_id}", help="Editar credencial", use_container_width=True):
            st.session_state["editing_id"] = cred_id
            st.rerun()
    with btn_cols[3]:
        if on_delete:
            if st.button("Eliminar", key=f"del_{cred_id}", help="Eliminar credencial", use_container_width=True):
                on_delete(cred_id)
