"""
views/dashboard.py — EssenceKey Dashboard

Leyes UX:
  - Miller: paginación ≤7 ítems
  - Jakob: iconos familiares
  - Fitts: CTAs grandes
  - Hick: 2 opciones de generación + transformador separado
"""

import html as _html
import random
import string
import streamlit as st
import pandas as pd
from core.storage import (
    load_credentials, add_credential, delete_credential,
    revoke_credential, update_credential, COLUMNS
)
from core.health_checker import evaluate
from core.password_transformer import transform
from components.semaforo import render_semaforo

_PAGE_SIZE  = 7
_CATEGORIES = ["General", "Trabajo", "Personal", "Finanzas", "Social", "Streaming", "Otro"]
_TRANSFORM_STYLES = {
    "Sin transformar": None,
    "Hacker Suave":    "hacker_suave",
    "Fonético":        "fonetico",
    "Directo":         "directo",
}


# ─── helpers ──────────────────────────────────────────────────────────────────

def _init_state():
    defaults = {
        "dash_page":     0,
        "show_form":     False,
        "dash_refresh":  0,
        "editing_id":    None,
        "detail_id":     None,
        "new_pwd_value": "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def _reload(master_password: str) -> pd.DataFrame:
    try:
        return load_credentials(master_password)
    except ValueError:
        st.error("Error al descifrar el vault.")
        return pd.DataFrame(columns=COLUMNS)


def _random_password(length: int = 16) -> str:
    chars = string.ascii_letters + string.digits + "!@#$%^&*-_=+"
    rng   = random.SystemRandom()
    pwd   = [rng.choice(string.ascii_uppercase), rng.choice(string.ascii_lowercase),
             rng.choice(string.digits), rng.choice("!@#$%^&*-_=+")]
    pwd  += [rng.choice(chars) for _ in range(length - 4)]
    rng.shuffle(pwd)
    return "".join(pwd)


def _apply_transform(style_key: str, base: str) -> str:
    key = _TRANSFORM_STYLES.get(style_key)
    if key and base:
        return transform(base, key)
    return base


def _metrics_bar(df: pd.DataFrame):
    total    = len(df)
    active   = len(df[df["active"].astype(str).str.lower() != "false"])
    strong   = sum(evaluate(r).level == "strong"   for r in df["password"] if r)
    insecure = sum(evaluate(r).level == "insecure" for r in df["password"] if r)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total", total)
    c2.metric("Activas", active)
    c3.metric("Seguras", strong)
    c4.metric("Inseguras", insecure,
              delta=f"-{insecure}" if insecure else None, delta_color="inverse")


# ─── Bloque de contraseña reutilizable ────────────────────────────────────────

def _password_field(form_key: str, buf_key: str) -> str:
    """
    Campo de contraseña sin StreamlitWidgetAlreadyInstantiatedError.

    Patrón seguro:
      - El widget text_input usa key=buf_key (Streamlit gestiona su valor).
      - Generar / Transformar NO escriben en buf_key directamente mientras
        el widget ya está en pantalla. En su lugar usan una clave auxiliar
        _pending_<buf_key> que se resuelve AL INICIO del próximo rerun,
        ANTES de que el widget se renderice.
    """
    pending_key = f"_pending_{buf_key}"

    # ── Aplicar valor pendiente ANTES de renderizar el widget ─────────────────
    # Si Generar o Transformar dejaron un valor pendiente en el rerun anterior,
    # lo inyectamos aquí cuando el widget aún no existe → sin error.
    if pending_key in st.session_state:
        st.session_state[buf_key] = st.session_state.pop(pending_key)

    # ── 2 opciones de modo (Ley de Hick) ──────────────────────────────────────
    gen_mode = st.radio(
        "Modo",
        ["Escribir la mía", "Aleatoria segura"],
        horizontal=True,
        label_visibility="collapsed",
        key=f"gen_mode_{form_key}",
    )

    # ── Campo de texto + botón Generar ────────────────────────────────────────
    col_input, col_btn = st.columns([4, 1])
    with col_input:
        st.text_input(
            "Contraseña",
            placeholder=("Escribe tu contraseña…"
                         if gen_mode == "Escribir la mía"
                         else "Pulsa Generar →"),
            type="password",
            label_visibility="collapsed",
            key=buf_key,
        )
    with col_btn:
        if st.button("Generar", key=f"btn_gen_{form_key}", use_container_width=True):
            # Escribe en la clave PENDIENTE — el widget aún no existe en el
            # próximo rerun cuando se resuelve al inicio de _password_field
            st.session_state[pending_key] = _random_password()
            st.rerun()

    # ── Transformador (expander colapsado) ────────────────────────────────────
    with st.expander("Transformador", expanded=False):
        st.caption("Aplica un estilo a la contraseña escrita arriba.")
        t_style = st.selectbox(
            "Estilo",
            list(_TRANSFORM_STYLES.keys()),
            label_visibility="collapsed",
            key=f"transform_style_{form_key}",
        )
        current_val = st.session_state.get(buf_key, "")
        can_transform = bool(current_val) and t_style != "Sin transformar"
        if st.button("Aplicar transformación", key=f"btn_transform_{form_key}",
                     use_container_width=True, disabled=not can_transform):
            # Mismo patrón: pendiente para el próximo rerun
            st.session_state[pending_key] = _apply_transform(t_style, current_val)
            st.rerun()

    # ── Vista previa en tiempo real ───────────────────────────────────────────
    current_val = st.session_state.get(buf_key, "")
    if current_val:
        render_semaforo(current_val, key=f"sem_{form_key}")
        st.code(current_val, language=None)

    return current_val


# ─── Modal de detalle + edición in-situ ───────────────────────────────────────

@st.dialog("Detalle de credencial", width="large")
def _show_detail_dialog(row: dict, master_password: str):
    cred_id   = row["id"]
    edit_mode = st.session_state.get(f"modal_edit_{cred_id}", False)

    if not edit_mode:
        # ── Vista de detalle ──────────────────────────────────────────────────
        site      = str(row.get("site", "—"))
        username  = str(row.get("username", "—"))
        password  = str(row.get("password", ""))
        category  = str(row.get("category", "—"))
        active    = str(row.get("active", "True")).lower() != "false"
        created   = str(row.get("created_at", "—"))
        last_used = str(row.get("last_used", "—"))

        col_info, col_health = st.columns([1.4, 1])
        with col_info:
            st.markdown(f"### {site}")

            st.markdown("**Usuario / Email**")
            st.code(username, language=None)

            st.markdown("**Contraseña**")
            show_pwd = st.checkbox("Mostrar contraseña", key=f"show_{cred_id}")
            st.code(password if show_pwd else "•" * max(len(password), 8), language=None)

            col_m1, col_m2 = st.columns(2)
            col_m1.markdown(f"**Categoría**\n\n`{category}`")
            col_m2.markdown(f"**Estado**\n\n`{'Activa' if active else 'Revocada'}`")
            st.markdown(f"**Creada:** `{created[:10] if len(created) >= 10 else created}`  "
                        f"**Último uso:** `{last_used[:10] if len(last_used) >= 10 else last_used}`")

        with col_health:
            st.markdown("**Seguridad**")
            render_semaforo(password, key=f"sem_detail_{cred_id}")

        st.divider()

        # ── Botones de acción ─────────────────────────────────────────────────
        col_a, col_b, col_c = st.columns(3)

        with col_a:
            # Revocar con confirmación
            if active:
                if st.button("Revocar acceso", use_container_width=True,
                             key=f"btn_rev_{cred_id}"):
                    st.session_state[f"confirm_rev_{cred_id}"] = True
                    st.rerun()
            else:
                if st.button("Restaurar acceso", use_container_width=True,
                             key=f"btn_restore_{cred_id}"):
                    update_credential(cred_id, {"active": True}, master_password)
                    st.session_state.dash_refresh += 1
                    st.session_state.detail_id = None
                    st.rerun()

        with col_b:
            if st.button("Editar", type="primary",
                         use_container_width=True, key=f"btn_edit_{cred_id}"):
                st.session_state[f"modal_edit_{cred_id}"] = True
                st.rerun()

        with col_c:
            # Eliminar con confirmación
            if st.button("Eliminar", use_container_width=True,
                         key=f"btn_del_{cred_id}"):
                st.session_state[f"confirm_del_{cred_id}"] = True
                st.rerun()

        # ── Diálogos de confirmación inline ───────────────────────────────────
        if st.session_state.get(f"confirm_rev_{cred_id}"):
            st.warning(
                "**¿Confirmar revocación de acceso?**\n\n"
                "Esta acción invalidará la credencial activa para **"
                f"{row.get('site', '')}**. Podrás restaurarla después "
                "desde el Panel de Permisos."
            )
            cc1, cc2 = st.columns(2)
            with cc1:
                if st.button("Sí, revocar", type="primary",
                             use_container_width=True, key=f"conf_rev_yes_{cred_id}"):
                    revoke_credential(cred_id, master_password)
                    st.session_state.dash_refresh += 1
                    st.session_state.detail_id = None
                    del st.session_state[f"confirm_rev_{cred_id}"]
                    st.rerun()
            with cc2:
                if st.button("Cancelar", use_container_width=True,
                             key=f"conf_rev_no_{cred_id}"):
                    del st.session_state[f"confirm_rev_{cred_id}"]
                    st.rerun()

        if st.session_state.get(f"confirm_del_{cred_id}"):
            st.error(
                "**¿Eliminar permanentemente esta credencial?**\n\n"
                f"Se eliminará **{row.get('site', '')}** ({row.get('username', '')}) "
                "del vault. **Esta acción no se puede deshacer.**"
            )
            cd1, cd2 = st.columns(2)
            with cd1:
                if st.button("Sí, eliminar definitivamente", type="primary",
                             use_container_width=True, key=f"conf_del_yes_{cred_id}"):
                    delete_credential(cred_id, master_password)
                    st.session_state.dash_refresh += 1
                    st.session_state.detail_id = None
                    del st.session_state[f"confirm_del_{cred_id}"]
                    st.rerun()
            with cd2:
                if st.button("Cancelar", use_container_width=True,
                             key=f"conf_del_no_{cred_id}"):
                    del st.session_state[f"confirm_del_{cred_id}"]
                    st.rerun()

    else:
        # ── Edición in-situ dentro del modal ──────────────────────────────────
        st.markdown("### Editar credencial")

        cur_cat = row.get("category", "General")
        col1, col2 = st.columns(2)
        with col1:
            new_site     = st.text_input("Sitio / App",
                                         value=str(row.get("site", "")),
                                         key=f"modal_site_{cred_id}")
            new_username = st.text_input("Usuario / Email",
                                         value=str(row.get("username", "")),
                                         key=f"modal_user_{cred_id}")
            new_category = st.selectbox("Categoría", _CATEGORIES,
                                        index=_CATEGORIES.index(cur_cat)
                                        if cur_cat in _CATEGORIES else 0,
                                        key=f"modal_cat_{cred_id}")

        with col2:
            st.markdown("**Nueva contraseña**")
            st.caption("Deja vacío para no cambiarla.")
            edit_buf = f"modal_pwd_{cred_id}"
            new_pwd = _password_field(f"modal_{cred_id}", edit_buf)

        st.divider()
        sc, cc = st.columns([3, 1])
        with sc:
            if st.button("Guardar cambios", type="primary",
                         use_container_width=True, key=f"modal_save_{cred_id}"):
                updates: dict = {}
                if new_site:     updates["site"]     = new_site
                if new_username: updates["username"] = new_username
                updates["category"] = new_category
                if new_pwd:
                    updates["password"] = new_pwd
                    updates["strength"] = str(evaluate(new_pwd).score)

                update_credential(cred_id, updates, master_password)
                st.success("Credencial actualizada.")
                st.session_state.dash_refresh += 1
                st.session_state[f"modal_edit_{cred_id}"] = False
                # Cerrar modal completamente — el widget modal_pwd se destruye
                # con el dialog, así no hay conflicto de widget ya instanciado
                st.session_state.detail_id = None
                st.rerun()
        with cc:
            if st.button("Cancelar", use_container_width=True,
                         key=f"modal_cancel_{cred_id}"):
                # Solo apagar el flag de edición y cerrar el modal.
                # NO tocar modal_pwd_<id> — ese widget ya está instanciado
                # en este rerun y escribirle causa StreamlitWidgetAlreadyInstantiatedError.
                # Al cerrarse el dialog, el widget se destruye automáticamente.
                st.session_state[f"modal_edit_{cred_id}"] = False
                st.session_state.detail_id = None
                st.rerun()


# ─── Tarjeta clickable ────────────────────────────────────────────────────────

def _render_card_clickable(row: dict):
    """
    Tarjeta 100% clickeable: el botón de Streamlit cubre toda la tarjeta
    con opacity:0 y position:absolute, de modo que cualquier clic en la
    tarjeta dispara el modal de detalle.
    """
    cred_id  = row.get("id", "")
    site     = _html.escape(str(row.get("site", "—")))
    username = _html.escape(str(row.get("username", "—")))
    password = str(row.get("password", ""))
    category = _html.escape(str(row.get("category", "General")))
    active   = str(row.get("active", "True")).lower() != "false"

    result  = evaluate(password)
    BAR_COL = {
        "insecure":   "var(--danger)",
        "acceptable": "var(--warn)",
        "strong":     "var(--ok)",
    }
    BORDER_COL = {
        "insecure":   "var(--danger-border)",
        "acceptable": "var(--warn-border)",
        "strong":     "var(--ok-border)",
    }
    bar_col    = BAR_COL[result.level]
    border_col = BORDER_COL[result.level]
    opacity    = "0.55" if not active else "1"
    bar_pct    = result.score
    status_pill = (
        "<span class='ek-inactive-pill'>Inactiva</span>"
        if not active else ""
    )

    # Wrapper relativo para superponer el botón invisible encima
    st.markdown(f"""
    <div style="position:relative;margin-bottom:var(--sp-8)">
      <div class="ek-card"
           style="opacity:{opacity};border-color:{border_col};
                  cursor:pointer;margin-bottom:0">
        <div style="display:flex;align-items:flex-start;
                    justify-content:space-between;gap:8px;margin-bottom:4px">
          <div class="ek-card-site">{site}{status_pill}</div>
          <span class="ek-card-pill">{category}</span>
        </div>
        <div class="ek-card-user">{username}</div>
        <div class="ek-card-bar-bg">
          <div style="width:{bar_pct}%;height:100%;background:{bar_col};
                      border-radius:var(--r-play)"></div>
        </div>
        <div class="ek-card-footer">
          <span class="ek-card-level" style="color:{bar_col}">
            <span style="width:7px;height:7px;border-radius:50%;
                         background:{bar_col};display:inline-block"></span>
            {result.label}
          </span>
          <span class="ek-card-score">{bar_pct}/100</span>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Botón de detalle bajo la tarjeta
    if st.button(
        "Ver más",
        key=f"detail_{cred_id}",
        use_container_width=True,
        help="Ver detalle de credencial",
    ):
        st.session_state.detail_id  = cred_id
        st.session_state.editing_id = None
        st.session_state.show_form  = False
        st.rerun()


# ─── Formulario nueva credencial ──────────────────────────────────────────────

def _new_credential_form(master_password: str):
    st.subheader("Nueva Credencial")

    col1, col2 = st.columns(2)
    with col1:
        site     = st.text_input("Sitio / App", placeholder="github.com",
                                 key="new_site")
        username = st.text_input("Usuario / Email", placeholder="usuario@email.com",
                                 key="new_user")
        category = st.selectbox("Categoría", _CATEGORIES, key="new_cat")

    with col2:
        st.markdown("**Contraseña**")
        new_pwd = _password_field("new_cred", "new_pwd_value")

    st.markdown("---")
    sc, cc = st.columns([3, 1])
    with sc:
        if st.button("Guardar Credencial", type="primary",
                     use_container_width=True, key="btn_save_new"):
            if not site or not username:
                st.warning("Sitio y usuario son obligatorios.")
            elif not new_pwd:
                st.warning("Escribe o genera una contraseña.")
            else:
                health = evaluate(new_pwd)
                add_credential(site, username, new_pwd, master_password,
                               category=category, strength=health.score)
                st.success(f"Credencial para **{site}** guardada.")
                st.session_state.show_form     = False
                st.session_state["_pending_new_pwd_value"] = ""  # se aplica al inicio del próximo rerun (el widget ya existe)
                st.session_state.dash_refresh  += 1
                st.rerun()
    with cc:
        if st.button("Cancelar", use_container_width=True, key="btn_cancel_new"):
            st.session_state.show_form     = False
            st.session_state["_pending_new_pwd_value"] = ""  # se aplica al inicio del próximo rerun (el widget ya existe)
            st.rerun()


# ─── Render principal ─────────────────────────────────────────────────────────

def render(master_password: str):
    _init_state()

    st.title("Panel principal")
    st.caption("Todas tus credenciales en un solo lugar, protegidas y cifradas.")

    df = _reload(master_password)
    _metrics_bar(df)
    st.divider()

    # ── Controles superiores ───────────────────────────────────────────────────
    col_btn, col_search, col_filter = st.columns([1.2, 2, 1.2])
    with col_btn:
        if st.button("+ Nueva Credencial", type="primary", use_container_width=True):
            st.session_state.show_form  = not st.session_state.show_form
            st.session_state.editing_id = None
            st.session_state.detail_id  = None
            st.session_state.dash_page  = 0
    with col_search:
        search = st.text_input("Buscar", placeholder="Buscar por sitio o usuario…",
                               label_visibility="collapsed", key="dash_search_input")
    with col_filter:
        cats = (["Todas"] + sorted(df["category"].dropna().unique().tolist())
                if len(df) > 0 else ["Todas"])
        cat_filter = st.selectbox("Categoría", cats, label_visibility="collapsed")

    # ── Modal de detalle ───────────────────────────────────────────────────────
    detail_id = st.session_state.detail_id
    if detail_id and len(df) > 0:
        detail_rows = df[df["id"] == detail_id]
        if len(detail_rows) > 0:
            _show_detail_dialog(detail_rows.iloc[0].to_dict(), master_password)

    # ── Formulario nueva credencial ────────────────────────────────────────────
    if st.session_state.show_form:
        with st.container(border=True):
            _new_credential_form(master_password)
        st.divider()

    # ── Filtrado ───────────────────────────────────────────────────────────────
    filtered = df.copy()
    if search:
        mask = (filtered["site"].str.contains(search, case=False, na=False) |
                filtered["username"].str.contains(search, case=False, na=False))
        filtered = filtered[mask]
    if cat_filter != "Todas":
        filtered = filtered[filtered["category"] == cat_filter]
    if len(filtered) > 0:
        filtered = filtered.copy()
        filtered["_score"] = filtered["password"].apply(
            lambda p: evaluate(str(p)).score if p else 0)
        filtered = filtered.sort_values("_score").drop(columns=["_score"])

    if len(filtered) == 0:
        st.markdown("""
        <div style="
            background:var(--surface);
            border:1px dashed var(--border);
            border-radius:var(--r-card);
            padding:3rem 2rem;
            text-align:center;
            color:var(--fog);
            font-size:var(--text-body);
            font-family:var(--font-ui);
            margin-top:16px;
        ">
            No hay credenciales guardadas aún.<br>
            <span style="font-size:var(--text-caption);color:var(--ash)">
                Pulsa <b>+ Nueva Credencial</b> para agregar la primera.
            </span>
        </div>""", unsafe_allow_html=True)
        return

    # ── Paginación — Ley de Miller (≤7) ───────────────────────────────────────
    total_pages = max(1, (len(filtered) + _PAGE_SIZE - 1) // _PAGE_SIZE)
    page  = min(st.session_state.dash_page, total_pages - 1)
    start = page * _PAGE_SIZE
    page_rows = filtered.iloc[start: start + _PAGE_SIZE]

    st.caption(f"Mostrando {start+1}–{min(start+_PAGE_SIZE, len(filtered))} "
               f"de {len(filtered)} · Página {page+1}/{total_pages}")

    rows_list = page_rows.to_dict("records")
    for i in range(0, len(rows_list), 2):
        col_a, col_b = st.columns(2, gap="medium")
        with col_a:
            _render_card_clickable(rows_list[i])
        with col_b:
            if i + 1 < len(rows_list):
                _render_card_clickable(rows_list[i + 1])

    if total_pages > 1:
        st.divider()
        p1, p2, p3 = st.columns([1, 2, 1])
        with p1:
            if st.button("← Anterior", disabled=(page == 0), use_container_width=True):
                st.session_state.dash_page = page - 1
                st.rerun()
        with p2:
            st.markdown(
                f"<div style='text-align:center;color:var(--fog);font-family:var(--font-ui);"
                f"font-size:var(--text-caption);padding-top:0.5rem'>"
                f"Página {page+1} de {total_pages}</div>",
                unsafe_allow_html=True,
            )
        with p3:
            if st.button("Siguiente →", disabled=(page >= total_pages-1), use_container_width=True):
                st.session_state.dash_page = page + 1
                st.rerun()