"""
views/ghost_access.py
Cuentas Inactivas (Ghost Access) — Sprint 4

Detecta credenciales sin actividad en +6 meses y sugiere revisarlas.

Leyes UX aplicadas:
  - Ley de Von Restorff: badge "CUENTA INACTIVA" destaca visualmente.
  - Ley de Jakob: flujo familiar de revisión y limpieza de cuentas.
  - Monitoreo Preventivo (objetivo UX del documento): alertas como apoyo, no castigo.
"""

import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from datetime import datetime, timedelta
from core.storage import load_credentials, revoke_credential, delete_credential, COLUMNS
from core.health_checker import evaluate

_INACTIVE_DAYS = 180  # 6 meses


def _init_state():
    if "ghost_refresh" not in st.session_state:
        st.session_state.ghost_refresh = 0


def _reload(master_password: str) -> pd.DataFrame:
    try:
        return load_credentials(master_password)
    except ValueError:
        st.error("Error al descifrar el vault.")
        return pd.DataFrame(columns=COLUMNS)


def _days_since(date_str: str) -> int:
    """Días transcurridos desde una fecha ISO. Retorna 0 si no puede parsear."""
    try:
        dt = datetime.fromisoformat(str(date_str))
        return (datetime.now() - dt).days
    except Exception:
        return 0


def _ghost_card_html(site: str, username: str, days: int, score: int, level: str,
                     dark: bool) -> str:
    """HTML de la tarjeta de cuenta fantasma — design system Things/Destiny.
    Adapta colores al tema activo para coherencia visual con el canvas.
    """
    bar_colors = {"insecure": "#ef4444", "acceptable": "#f59e0b", "strong": "#34d399"}
    bar_col = bar_colors.get(level, "#f59e0b")

    if dark:
        card_bg     = "#1c1f24"
        card_border = "#2d323b"
        ink_col     = "#f0f2f5"
        fog_col     = "#9ba1a6"
        badge_bg    = "#23272e"
        badge_bdr   = "#2d323b"
        urgency_col = "#ef4444" if days > 365 else "#f59e0b" if days > 270 else "#fb923c"
    else:
        card_bg     = "#ffffff"
        card_border = "#dfe3e8"
        ink_col     = "#303336"
        fog_col     = "#838b96"
        badge_bg    = "#f7f8fa"
        badge_bdr   = "#dfe3e8"
        urgency_col = "#dc2626" if days > 365 else "#d97706" if days > 270 else "#ea580c"

    urgency_label = "Alta" if days > 365 else "Media" if days > 270 else "Baja"

    return f"""<!DOCTYPE html>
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
    background:{card_bg};
    border:1px solid {card_border};
    border-radius:18px;
    padding:14px 16px;
    box-shadow:0 2px 8px rgba(0,0,0,0.18),0 0 2px rgba(0,0,0,0.1);
  }}
  .top{{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px}}
  .site{{font-size:14px;font-weight:600;color:{ink_col};line-height:1.3}}
  .user{{font-size:12px;color:{fog_col};margin-top:2px}}
  .ghost-badge{{
    background:{badge_bg};
    border:1px solid {badge_bdr};
    color:{fog_col};
    font-size:10px;font-weight:600;
    padding:2px 9px;border-radius:999px;
    text-transform:uppercase;
    letter-spacing:0.5px;white-space:nowrap;
  }}
  .days{{font-size:22px;font-weight:800;color:{urgency_col};text-align:center;margin:4px 0;line-height:1.2}}
  .days-label{{font-size:11px;color:{fog_col};text-align:center;margin-bottom:6px}}
  .bar-bg{{background:rgba(128,128,128,0.12);border-radius:999px;height:4px;margin:8px 0 6px 0;overflow:hidden}}
  .bar-fill{{width:{score}%;height:100%;background:{bar_col};border-radius:999px}}
  .bottom{{display:flex;justify-content:space-between;align-items:center}}
  .meta{{font-size:11px;color:{fog_col}}}
</style>
</head>
<body>
<div class="card">
  <div class="top">
    <div>
      <div class="site">{site}</div>
      <div class="user">{username}</div>
    </div>
    <span class="ghost-badge">Inactiva</span>
  </div>
  <div class="days">{days}</div>
  <div class="days-label">días sin actividad</div>
  <div class="bar-bg"><div class="bar-fill"></div></div>
  <div class="bottom">
    <span class="meta">Urgencia: {urgency_label}</span>
    <span class="meta">Salud: {score}/100</span>
  </div>
</div>
</body>
</html>"""


def render(master_password: str):
    _init_state()

    dark = st.session_state.get("ek_theme", "dark") == "dark"

    st.title("Ghost Access")
    st.caption(
        "Cuentas sin actividad en los últimos 6 meses. "
        "Revócalas o elimínalas para reducir el riesgo de cuentas olvidadas."
    )

    df = _reload(master_password)

    if len(df) == 0:
        st.info("No hay credenciales guardadas aún.")
        return

    # ── Detectar cuentas inactivas ─────────────────────────────────────────────
    df = df.copy()
    df["_days"] = df["last_used"].apply(_days_since)
    ghosts = df[df["_days"] >= _INACTIVE_DAYS].sort_values("_days", ascending=False)
    active_df = df[df["_days"] < _INACTIVE_DAYS]

    # ── Métricas ───────────────────────────────────────────────────────────────
    c1, c2, c3 = st.columns(3)
    c1.metric("Cuentas inactivas", len(ghosts))
    c2.metric("Cuentas activas",   len(active_df))
    c3.metric("Umbral",            f"{_INACTIVE_DAYS} días")

    st.divider()

    if len(ghosts) == 0:
        st.success(
            "Sin cuentas inactivas. "
            "Todas tus credenciales han sido usadas en los últimos 6 meses."
        )
        # Mostrar igualmente el estado general
        with st.expander("Ver todas las credenciales por antigüedad"):
            for _, row in df.sort_values("_days", ascending=False).iterrows():
                days = int(row["_days"])
                color = "#ef4444" if days > 180 else "#f59e0b" if days > 90 else "#34d399"
                st.markdown(
                    f"<span style='color:{color}'>●</span> **{row['site']}** — "
                    f"{row['username']} — {days} días",
                    unsafe_allow_html=True
                )
        return

    # ── Alerta informativa — Monitoreo Preventivo (no punitivo) ───────────────
    st.warning(
        f"Tienes **{len(ghosts)} cuenta(s) inactiva(s)**. "
        "Revisa si aún las necesitas. Si no, revoca o elimina su acceso."
    )

    # ── Acciones masivas — Ley de Fitts ───────────────────────────────────────
    col_rv, col_del = st.columns(2)
    with col_rv:
        if st.button("Revocar todas",
                     use_container_width=True, type="primary"):
            for cid in ghosts["id"].tolist():
                revoke_credential(cid, master_password)
            st.success(f"{len(ghosts)} cuentas revocadas.")
            st.session_state.ghost_refresh += 1
            st.rerun()
    with col_del:
        if st.button("Eliminar todas",
                     use_container_width=True):
            for cid in ghosts["id"].tolist():
                delete_credential(cid, master_password)
            st.success(f"{len(ghosts)} cuentas eliminadas.")
            st.session_state.ghost_refresh += 1
            st.rerun()

    st.divider()

    # ── Cards de cuentas fantasma ──────────────────────────────────────────────
    st.subheader(f"{len(ghosts)} cuenta(s) inactiva(s)")

    rows_list = ghosts.to_dict("records")
    for i in range(0, len(rows_list), 2):
        col_a, col_b = st.columns(2, gap="medium")

        for col, idx in [(col_a, i), (col_b, i + 1)]:
            if idx >= len(rows_list):
                break
            row = rows_list[idx]
            site     = str(row.get("site", "—"))
            username = str(row.get("username", "—"))
            password = str(row.get("password", ""))
            days     = int(row.get("_days", 0))
            cred_id  = row.get("id", "")
            health   = evaluate(password)

            with col:
                components.html(
                    _ghost_card_html(site, username, days, health.score, health.level, dark),
                    height=155, scrolling=False
                )
                # Acciones individuales
                bc1, bc2 = st.columns(2)
                with bc1:
                    if st.button("Revocar", key=f"ghost_rev_{cred_id}",
                                 use_container_width=True):
                        revoke_credential(cred_id, master_password)
                        st.session_state.ghost_refresh += 1
                        st.rerun()
                with bc2:
                    if st.button("Eliminar", key=f"ghost_del_{cred_id}",
                                 use_container_width=True):
                        delete_credential(cred_id, master_password)
                        st.session_state.ghost_refresh += 1
                        st.rerun()

    # ── Nota educativa ─────────────────────────────────────────────────────────
    st.divider()
    st.info(
        "**Por qué importa:** Las cuentas olvidadas son una puerta trasera. "
        "Si una de esas contraseñas fue filtrada en un breach, un atacante puede "
        "acceder sin que te enteres. Mantén activo solo lo que usas."
    )
