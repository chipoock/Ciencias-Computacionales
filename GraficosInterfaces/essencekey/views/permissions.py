"""
views/permissions.py
Panel de Control y Gestión de Permisos — Sprint 4

Leyes UX aplicadas:
  - Ley de Fitts: acciones principales (toggle activo/revocado) son grandes y claras.
  - Ley de Jakob: tabla familiar estilo gestor de contraseñas conocido.
  - Ley de Miller: agrupación por categoría, máximo 7 items visibles por grupo.
"""

import streamlit as st
import pandas as pd
from datetime import datetime
from core.storage import load_credentials, revoke_credential, update_credential, COLUMNS
from core.health_checker import evaluate

_PAGE_SIZE = 7


def _init_state():
    if "perm_refresh" not in st.session_state:
        st.session_state.perm_refresh = 0
    if "perm_filter" not in st.session_state:
        st.session_state.perm_filter = "Todas"


def _reload(master_password: str) -> pd.DataFrame:
    try:
        return load_credentials(master_password)
    except ValueError:
        st.error("Error al descifrar el vault.")
        return pd.DataFrame(columns=COLUMNS)


def _plural(n: int) -> str:
    return "1 credencial" if n == 1 else f"{n} credenciales"


@st.dialog("Confirmar acción")
def _confirm_dialog(action: str, ids: list, master_password: str, site: str = ""):
    """Ventana de confirmación antes de revocar / restaurar accesos."""
    n = len(ids)

    if action == "revoke_one":
        st.markdown(f"¿Seguro que quieres revocar el acceso de **{site}**?")
        st.caption("La credencial quedará marcada como Revocada. "
                   "Podrás restaurarla cuando quieras.")
        ok_label = "Sí, revocar"
    elif action == "revoke_all":
        st.markdown(f"¿Seguro que quieres revocar el acceso de **{_plural(n)}**?")
        st.caption("Se aplicará a las credenciales que ves con el filtro actual. "
                   "Podrás restaurarlas después.")
        ok_label = "Sí, revocar todas" if n != 1 else "Sí, revocar"
    else:  # restore_all
        st.markdown(f"¿Seguro que quieres restaurar el acceso de **{_plural(n)}**?")
        st.caption("Volverán a quedar activas las credenciales que ves "
                   "con el filtro actual.")
        ok_label = "Sí, restaurar todas" if n != 1 else "Sí, restaurar"

    c_cancel, c_ok = st.columns(2)
    with c_cancel:
        if st.button("Cancelar", use_container_width=True, key="perm_dlg_cancel"):
            st.rerun()
    with c_ok:
        if st.button(ok_label, type="primary", use_container_width=True,
                     key="perm_dlg_ok"):
            if action == "restore_all":
                for cid in ids:
                    update_credential(cid, {"active": True}, master_password)
                st.session_state.perm_flash = f"Se restauró el acceso de {_plural(n)}."
            else:
                for cid in ids:
                    revoke_credential(cid, master_password)
                st.session_state.perm_flash = (
                    f"Se revocó el acceso de {site}." if action == "revoke_one"
                    else f"Se revocó el acceso de {_plural(n)}."
                )
            st.session_state.perm_refresh += 1
            st.rerun()


def _status_badge(active: bool) -> str:
    if active:
        return (
            "<span style='"
            "background:var(--ok-bg);border:1px solid var(--ok-border);"
            "color:var(--ok);font-size:11px;font-weight:600;padding:3px 10px;"
            "border-radius:999px;text-transform:uppercase;"
            "font-family:ui-sans-serif,system-ui,sans-serif;"
            "'>Activo</span>"
        )
    return (
        "<span style='"
        "background:var(--danger-bg);border:1px solid var(--danger-border);"
        "color:var(--danger);font-size:11px;font-weight:600;padding:3px 10px;"
        "border-radius:999px;text-transform:uppercase;"
        "font-family:ui-sans-serif,system-ui,sans-serif;"
        "'>Revocado</span>"
    )


def _health_badge(password: str) -> str:
    r = evaluate(password)
    STYLES = {
        "insecure":   ("var(--danger-bg)", "var(--danger-border)", "var(--danger)"),
        "acceptable": ("var(--warn-bg)",   "var(--warn-border)",   "var(--warn)"),
        "strong":     ("var(--ok-bg)",     "var(--ok-border)",     "var(--ok)"),
    }
    bg, border, text = STYLES[r.level]
    dot_colors = {
        "insecure":   "var(--danger)",
        "acceptable": "var(--warn)",
        "strong":     "var(--ok)",
    }
    dot_col = dot_colors[r.level]
    dot = (
        f"<span style='display:inline-block;width:7px;height:7px;"
        f"border-radius:50%;background:{dot_col};"
        f"margin-right:5px;vertical-align:middle'></span>"
    )
    return (
        f"<span style='background:{bg};border:1px solid {border};"
        f"color:{text};font-size:11px;font-weight:600;padding:3px 8px;"
        f"border-radius:999px;"
        f"font-family:ui-sans-serif,system-ui,sans-serif;"
        f"'>{dot}{r.score}/100</span>"
    )


def render(master_password: str):
    _init_state()

    st.title("Panel de Permisos")
    st.caption(
        "Gestiona el acceso de cada credencial. "
        "Revoca permisos de sitios que ya no usas para reducir tu superficie de ataque."
    )

    flash = st.session_state.pop("perm_flash", None)
    if flash:
        st.success(flash)

    df = _reload(master_password)

    if len(df) == 0:
        st.info("No hay credenciales guardadas aún. Ve al Panel principal para agregar una.")
        return

    # ── Métricas ───────────────────────────────────────────────────────────────
    total   = len(df)
    active  = (df["active"].astype(str).str.lower() != "false").sum()
    revoked = total - active

    c1, c2, c3 = st.columns(3)
    c1.metric("Total de sitios", total)
    c2.metric("Accesos activos", int(active))
    c3.metric("Revocados", int(revoked),
              delta=f"-{revoked}" if revoked else None, delta_color="off")

    st.divider()

    # ── Filtros ────────────────────────────────────────────────────────────────
    col_f1, col_f2, col_f3 = st.columns([2, 1.5, 1.5])
    with col_f1:
        search = st.text_input(
            "Buscar sitio",
            placeholder="Filtrar por sitio o usuario…",
            label_visibility="collapsed",
            key="perm_search"
        )
    with col_f2:
        categories = ["Todas"] + sorted(df["category"].dropna().unique().tolist())
        cat_filter = st.selectbox("Categoría", categories,
                                  label_visibility="collapsed", key="perm_cat")
    with col_f3:
        status_filter = st.selectbox(
            "Estado",
            ["Todos", "Activos", "Revocados"],
            label_visibility="collapsed",
            key="perm_status"
        )

    # ── Filtrar ────────────────────────────────────────────────────────────────
    filtered = df.copy()
    if search:
        mask = (
            filtered["site"].str.contains(search, case=False, na=False) |
            filtered["username"].str.contains(search, case=False, na=False)
        )
        filtered = filtered[mask]
    if cat_filter != "Todas":
        filtered = filtered[filtered["category"] == cat_filter]
    if status_filter == "Activos":
        filtered = filtered[filtered["active"].astype(str).str.lower() != "false"]
    elif status_filter == "Revocados":
        filtered = filtered[filtered["active"].astype(str).str.lower() == "false"]

    st.caption(f"{len(filtered)} credenciales encontradas")

    # Qué cambiaría realmente cada acción global (solo lo que está en el filtro)
    _is_active = filtered["active"].astype(str).str.lower() != "false"
    ids_to_revoke  = filtered.loc[_is_active,  "id"].tolist()
    ids_to_restore = filtered.loc[~_is_active, "id"].tolist()

    # ── Acciones globales — Ley de Fitts: botones grandes ─────────────────────
    col_ra, col_rv = st.columns(2)
    with col_ra:
        if st.button("Restaurar todos", use_container_width=True,
                     disabled=len(ids_to_restore) == 0):
            _confirm_dialog("restore_all", ids_to_restore, master_password)
    with col_rv:
        if st.button("Revocar todos", use_container_width=True,
                     type="primary" if status_filter == "Activos" else "secondary",
                     disabled=len(ids_to_revoke) == 0):
            _confirm_dialog("revoke_all", ids_to_revoke, master_password)

    st.divider()

    # ── Tabla de permisos ──────────────────────────────────────────────────────
    if len(filtered) == 0:
        st.warning("No hay credenciales que coincidan con el filtro.")
        return

    # Cabecera
    hc = st.columns([3, 2, 1.5, 1.5, 1, 1])
    hc[0].markdown("**Sitio**")
    hc[1].markdown("**Usuario**")
    hc[2].markdown("**Categoría**")
    hc[3].markdown("**Salud**")
    hc[4].markdown("**Estado**")
    hc[5].markdown("**Acción**")
    st.markdown("<hr style='margin:4px 0 8px 0;border-color:var(--border)'>",
                unsafe_allow_html=True)

    for _, row in filtered.iterrows():
        cred_id  = row["id"]
        site     = str(row.get("site", "—"))
        username = str(row.get("username", "—"))
        category = str(row.get("category", "—"))
        password = str(row.get("password", ""))
        active   = str(row.get("active", "True")).lower() != "false"

        rc = st.columns([3, 2, 1.5, 1.5, 1, 1])

        rc[0].markdown(f"**{site}**")
        rc[1].markdown(
            f"<span style='color:var(--fog);font-size:var(--text-caption);"
            f"font-family:var(--font-ui)'>{username}</span>",
            unsafe_allow_html=True,
        )
        rc[2].markdown(
            f"<span style='color:var(--ash);font-size:var(--text-caption);"
            f"font-family:var(--font-ui)'>{category}</span>",
            unsafe_allow_html=True,
        )
        rc[3].markdown(_health_badge(password), unsafe_allow_html=True)
        rc[4].markdown(_status_badge(active), unsafe_allow_html=True)

        # Ley de Fitts: toggle de acción es el elemento más accesible de la fila
        with rc[5]:
            if active:
                if st.button("×", key=f"perm_rev_{cred_id}",
                             help="Revocar acceso", use_container_width=True):
                    _confirm_dialog("revoke_one", [cred_id], master_password, site)
            else:
                if st.button("↩", key=f"perm_res_{cred_id}",
                             help="Restaurar acceso", use_container_width=True):
                    update_credential(cred_id, {"active": True}, master_password)
                    st.session_state.perm_refresh += 1
                    st.rerun()

        st.markdown("<hr style='margin:2px 0;border-color:var(--border)'>",
                    unsafe_allow_html=True)

    # ── Nota educativa — monitoreo preventivo (objetivo UX del documento) ──────
    st.divider()
    st.info(
        "**Consejo de seguridad:** Revoca el acceso de sitios que no has visitado "
        "en más de 6 meses. Menos cuentas activas = menor superficie de ataque. "
        "Puedes ver las cuentas inactivas en **Ghost Access**."
    )