"""
pages/transformer.py
Transformador de Contraseñas — Sprint 2 / Redesign v2

Layout: 3 paneles numerados en flujo vertical claro
  Panel izquierdo  — 1. Tus contraseñas base (input + estado actual compacto)
  Panel central    — 2. Elige un estilo (segmented control + descripción + CTA)
  Panel derecho    — 3. Resultado (tarjeta resultado + comparación + contraseña)

Leyes UX aplicadas:
  - Ley de Hick: exactamente 3 estilos de transformación → decisión rápida.
  - Ley de Von Restorff: indicadores de color destacan estado sin texto denso.
  - Ley de Fitts: botón "Transformar" es el CTA más grande del panel central.
  - Ley de Miller: resultado en 3 bloques claros, sin diagnóstico abrumador.
"""

import streamlit as st
import streamlit.components.v1 as _c
from core.password_transformer import STYLES, transform
from core.health_checker import evaluate

# ── SVG icons para cada estilo ────────────────────────────────────────────────
_STYLE_ICONS = {
    "hacker_suave": (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2"/>'
        '<path d="m8 21 4-4 4 4M12 17v4"/></svg>'
    ),
    "fonetico": (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round"><path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/>'
        '<path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="23"/>'
        '<line x1="8" y1="23" x2="16" y2="23"/></svg>'
    ),
    "directo": (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>'
    ),
}

# ── Color helpers ─────────────────────────────────────────────────────────────
_LEVEL_COLORS = {
    "insecure":   {"accent": "#ef4444", "bg": "rgba(239,68,68,0.10)",   "border": "rgba(239,68,68,0.30)"},
    "acceptable": {"accent": "#f59e0b", "bg": "rgba(245,158,11,0.10)",  "border": "rgba(245,158,11,0.30)"},
    "strong":     {"accent": "#34d399", "bg": "rgba(52,211,153,0.08)",  "border": "rgba(52,211,153,0.28)"},
}

_LEVEL_LABEL = {
    "insecure":   "Insegura",
    "acceptable": "Aceptable",
    "strong":     "Robusta",
}


def _health_dot(level: str) -> str:
    """Punto de color SVG inline para indicador de estado."""
    c = _LEVEL_COLORS[level]["accent"]
    return (
        f"<span style='display:inline-block;width:9px;height:9px;"
        f"border-radius:50%;background:{c};margin-right:6px;"
        f"vertical-align:middle;flex-shrink:0'></span>"
    )


def _current_state_card(score: int, level: str, dark: bool) -> str:
    """Tarjeta compacta de estado actual — sin tips ni diagnóstico denso."""
    c = _LEVEL_COLORS[level]
    pct = score
    surface = "#1c1f24" if dark else "#ffffff"
    border  = "#2d323b"  if dark else "#dfe3e8"
    ink     = "#f0f2f5"  if dark else "#303336"
    fog     = "#9ba1a6"  if dark else "#838b96"
    return f"""
    <div style="
        background:{surface};
        border:1px solid {border};
        border-radius:14px;
        padding:14px 16px;
        box-shadow:0 2px 8px rgba(0,0,0,0.14),0 0 2px rgba(0,0,0,0.08);
    ">
        <div style="font-size:12px;font-weight:600;color:{fog};
                    text-transform:uppercase;letter-spacing:0.5px;
                    margin-bottom:10px;font-family:ui-sans-serif,system-ui,sans-serif">
            Estado Actual
        </div>
        <!-- bar -->
        <div style="background:rgba(128,128,128,0.12);border-radius:999px;
                    height:5px;margin-bottom:10px;overflow:hidden">
            <div style="width:{pct}%;height:100%;background:{c['accent']};
                        border-radius:999px;transition:width 0.3s ease"></div>
        </div>
        <!-- row -->
        <div style="display:flex;justify-content:space-between;align-items:center">
            <div style="display:flex;align-items:center;gap:0">
                <span style="display:inline-block;width:9px;height:9px;border-radius:50%;
                             background:{c['accent']};margin-right:7px;flex-shrink:0"></span>
                <span style="font-size:13px;color:{ink};font-family:ui-sans-serif,system-ui,sans-serif">
                    Estado: <strong style="color:{c['accent']}">{_LEVEL_LABEL[level]}</strong>
                </span>
            </div>
            <span style="font-size:13px;font-weight:700;color:{c['accent']};
                         font-family:ui-sans-serif,system-ui,sans-serif">
                {pct}/100
            </span>
        </div>
    </div>"""


def _result_card(score: int, level: str, dark: bool) -> str:
    """Tarjeta de resultado de transformación."""
    c = _LEVEL_COLORS[level]
    pct = score
    surface = "#1c1f24" if dark else "#ffffff"
    border  = c["border"]
    ink     = "#f0f2f5"  if dark else "#303336"
    fog     = "#9ba1a6"  if dark else "#838b96"
    label   = _LEVEL_LABEL[level]
    return f"""
    <div style="
        background:{surface};
        border:1px solid {border};
        border-radius:14px;
        padding:16px 18px;
        box-shadow:0 2px 8px rgba(0,0,0,0.16),0 0 2px rgba(0,0,0,0.08);
        margin-bottom:2px;
    ">
        <div style="font-size:12px;font-weight:600;color:{fog};
                    text-transform:uppercase;letter-spacing:0.5px;
                    margin-bottom:10px;font-family:ui-sans-serif,system-ui,sans-serif">
            Resultado de la transformación
        </div>
        <div style="background:rgba(128,128,128,0.12);border-radius:999px;
                    height:6px;margin-bottom:12px;overflow:hidden">
            <div style="width:{pct}%;height:100%;background:{c['accent']};border-radius:999px"></div>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
            <span style="font-size:14px;color:{ink};font-family:ui-sans-serif,system-ui,sans-serif">
                Estado:
            </span>
            <span style="font-size:14px;font-weight:700;color:{c['accent']};
                         font-family:ui-sans-serif,system-ui,sans-serif">
                {label}
            </span>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center">
            <span style="font-size:14px;color:{ink};font-family:ui-sans-serif,system-ui,sans-serif">
                Score Nuevo:
            </span>
            <span style="font-size:16px;font-weight:800;color:{c['accent']};
                         font-family:ui-sans-serif,system-ui,sans-serif">
                {pct}/100
            </span>
        </div>
    </div>"""


def _score_comparison_html(orig_score: int, orig_level: str,
                            new_score: int, new_level: str, dark: bool) -> str:
    """Comparación lado a lado de scores con barras."""
    oc = _LEVEL_COLORS[orig_level]["accent"]
    nc = _LEVEL_COLORS[new_level]["accent"]
    delta = new_score - orig_score
    delta_str = f"+{delta}" if delta >= 0 else str(delta)
    delta_col = "#34d399" if delta >= 0 else "#ef4444"
    surface = "#1c1f24" if dark else "#ffffff"
    border  = "#2d323b"  if dark else "#dfe3e8"
    ink     = "#f0f2f5"  if dark else "#303336"
    fog     = "#9ba1a6"  if dark else "#838b96"
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{background:transparent;
       font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
       padding:2px}}
  .card{{background:{surface};border:1px solid {border};border-radius:14px;
         padding:14px 16px;box-shadow:0 2px 8px rgba(0,0,0,0.14),0 0 2px rgba(0,0,0,0.06)}}
  .head{{font-size:11px;font-weight:600;color:{fog};text-transform:uppercase;
         letter-spacing:0.5px;margin-bottom:12px}}
  .row{{display:flex;flex-direction:column;gap:10px}}
  .item{{display:flex;flex-direction:column;gap:4px}}
  .meta{{display:flex;justify-content:space-between;align-items:center}}
  .lbl{{font-size:12px;font-weight:600;color:{fog}}}
  .score-val{{font-size:13px;font-weight:700}}
  .bar-bg{{background:rgba(128,128,128,0.13);border-radius:999px;height:6px;overflow:hidden}}
  .bar-fill{{height:100%;border-radius:999px}}
</style>
</head><body>
<div class="card">
  <div class="head">Score Comparison</div>
  <div class="row">
    <div class="item">
      <div class="meta">
        <span class="lbl">Original</span>
        <span class="score-val" style="color:{oc}">{orig_score}/100</span>
      </div>
      <div class="bar-bg">
        <div class="bar-fill" style="width:{orig_score}%;background:{oc}"></div>
      </div>
    </div>
    <div class="item">
      <div class="meta">
        <span class="lbl">Nuevo</span>
        <span class="score-val" style="color:{nc}">{new_score}/100
          <span style="font-size:11px;font-weight:700;color:{delta_col};margin-left:4px">{delta_str}</span>
        </span>
      </div>
      <div class="bar-bg">
        <div class="bar-fill" style="width:{new_score}%;background:{nc}"></div>
      </div>
    </div>
  </div>
</div>
</body></html>"""


def _transformed_card_html(password: str, dark: bool) -> str:
    """Tarjeta de contraseña transformada con texto grande."""
    surface = "#1c1f24" if dark else "#ffffff"
    border  = "#2d323b"  if dark else "#dfe3e8"
    ink     = "#f0f2f5"  if dark else "#303336"
    fog     = "#9ba1a6"  if dark else "#838b96"
    # Mask: show first 4 chars as •, rest visible
    masked = "•" * min(4, len(password)) + password[min(4, len(password)):]
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{background:transparent;
       font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
       padding:2px}}
  .card{{background:{surface};border:1px solid {border};border-radius:14px;
         padding:14px 18px;box-shadow:0 2px 8px rgba(0,0,0,0.14),0 0 2px rgba(0,0,0,0.06)}}
  .head{{font-size:11px;font-weight:600;color:{fog};text-transform:uppercase;
         letter-spacing:0.5px;margin-bottom:12px}}
  .pwd{{font-size:22px;font-weight:700;color:{ink};
        letter-spacing:1.5px;font-family:ui-monospace,'SF Mono',Consolas,monospace;
        word-break:break-all;line-height:1.3}}
</style>
</head><body>
<div class="card">
  <div class="head">Contraseña Transformada</div>
  <div class="pwd">{masked}</div>
</div>
</body></html>"""


def _style_pill_css(dark: bool) -> str:
    surface = "#1c1f24" if dark else "#ffffff"
    border  = "#2d323b"  if dark else "#dfe3e8"
    active_bg  = "rgba(79,145,251,0.15)" if dark else "rgba(37,118,235,0.10)"
    active_bdr = "#4f91fb" if dark else "#2576eb"
    fog     = "#9ba1a6"  if dark else "#838b96"
    return f"""
    <style>
    /* ── Segmented style selector ── */
    .ek-style-selector {{
        display:flex;gap:8px;margin-bottom:12px;
    }}
    .ek-style-pill {{
        flex:1;
        background:{surface};
        border:1.5px solid {border};
        border-radius:10px;
        padding:10px 8px;
        cursor:pointer;
        text-align:center;
        transition:border-color 0.15s,background 0.15s;
        font-family:ui-sans-serif,system-ui,sans-serif;
        color:{fog};
        font-size:12px;
        font-weight:600;
        user-select:none;
    }}
    .ek-style-pill:hover {{
        border-color:{active_bdr};
    }}
    .ek-style-pill.active {{
        background:{active_bg};
        border-color:{active_bdr};
        color:{"#4f91fb" if dark else "#2576eb"};
    }}
    </style>"""


from html import escape as _esc


def _compare_grid_html(previews: dict, style_key: str, dark: bool) -> str:
    """Cuadrícula compacta 2×2 para comparar los 3 estilos."""
    surface = "#1c1f24" if dark else "#ffffff"
    border  = "#2d323b"  if dark else "#dfe3e8"
    ink     = "#f0f2f5"  if dark else "#303336"
    fog     = "#9ba1a6"  if dark else "#838b96"
    active_col = "#4f91fb" if dark else "#2576eb"
    items = ""
    for k, result in previews.items():
        h = evaluate(result)
        c = _LEVEL_COLORS[h.level]["accent"]
        selected = k == style_key
        sel_style = f"border-color:{active_col};outline:1px solid {active_col}" if selected else ""
        label = STYLES[k]["label"]
        shown = _esc(result)  # contraseña completa (antes se ocultaban los primeros 4 caracteres)
        items += f"""
        <div style="background:{surface};border:1px solid {border};{sel_style}
                    border-radius:10px;padding:10px 12px;min-width:0">
            <div style="font-size:11px;font-weight:600;color:{"" + active_col if selected else fog};
                        margin-bottom:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">
                {label}{"  ←" if selected else ""}
            </div>
            <div style="font-size:12px;font-weight:600;color:{ink};
                        font-family:ui-monospace,'SF Mono',Consolas,monospace;
                        white-space:normal;overflow-wrap:anywhere;line-height:1.35;
                        margin-bottom:4px">{shown}</div>
            <div style="font-size:11px;color:{c};font-weight:600">{h.label} · {h.score}/100</div>
        </div>"""

    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{background:transparent;
       font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
       padding:2px}}
  .grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
</style>
</head><body>
<div class="grid">{items}</div>
</body></html>"""


# ─────────────────────────────────────────────────────────────────────────────
# Render principal
# ─────────────────────────────────────────────────────────────────────────────

def render():
    dark = st.session_state.get("ek_theme", "dark") == "dark"

    st.title("Transformador de Contraseñas")
    st.caption(
        "Fortalece tu contraseña sin perder su esencia. "
        "Elige un estilo y el sistema la blindará por ti."
    )

    # ── Scoped CSS ────────────────────────────────────────────────────────────
    st.markdown("""
    <style>
    /* Extra bottom margin on the Panel-1 bordered container */
    [data-testid="stVerticalBlockBorderWrapper"]:first-of-type {
        margin-bottom: 24px !important;
    }
    /* Scoped to transformer_style radio via key attribute on the parent widget */
    div[data-testid="stRadio"]:has(input[aria-label="Hacker Suave"],
                                   input[aria-label="Fonético"],
                                   input[aria-label="Directo"]) > div {
        display: flex !important;
        flex-direction: row !important;
        gap: 6px !important;
        flex-wrap: nowrap !important;
    }
    div[data-testid="stRadio"]:has(input[aria-label="Hacker Suave"]) label,
    div[data-testid="stRadio"]:has(input[aria-label="Fonético"]) label,
    div[data-testid="stRadio"]:has(input[aria-label="Directo"]) label {
        flex: 1 !important;
        background: var(--surface-2) !important;
        border: 1.5px solid var(--border) !important;
        border-radius: 8px !important;
        padding: 8px 6px !important;
        text-align: center !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        color: var(--fog) !important;
        cursor: pointer !important;
        transition: border-color 0.15s, background 0.15s !important;
        justify-content: center !important;
    }
    div[data-testid="stRadio"]:has(input[aria-label="Hacker Suave"]) label:hover,
    div[data-testid="stRadio"]:has(input[aria-label="Fonético"]) label:hover,
    div[data-testid="stRadio"]:has(input[aria-label="Directo"]) label:hover {
        border-color: var(--signal) !important;
        color: var(--signal) !important;
    }
    div[data-testid="stRadio"]:has(input[aria-label="Hacker Suave"]) [aria-checked="true"] + label,
    div[data-testid="stRadio"]:has(input[aria-label="Fonético"]) [aria-checked="true"] + label,
    div[data-testid="stRadio"]:has(input[aria-label="Directo"]) [aria-checked="true"] + label {
        background: var(--signal-bg) !important;
        border-color: var(--signal) !important;
        color: var(--signal) !important;
    }
    /* hide the actual radio circle for these */
    div[data-testid="stRadio"]:has(input[aria-label="Hacker Suave"]) input[type="radio"],
    div[data-testid="stRadio"]:has(input[aria-label="Fonético"]) input[type="radio"],
    div[data-testid="stRadio"]:has(input[aria-label="Directo"]) input[type="radio"] {
        display: none !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # ── 3 paneles numerados ───────────────────────────────────────────────────
    col_left, col_center, col_right = st.columns([1.1, 1.2, 1.2], gap="medium")

    # ═══════════════════════════════════════════════════════════════════════
    # PANEL 1 — Tus contraseñas base
    # ═══════════════════════════════════════════════════════════════════════
    with col_left:
        st.markdown(
            "<div style='font-size:11px;font-weight:700;color:var(--signal);"
            "text-transform:uppercase;letter-spacing:1px;margin-bottom:6px;"
            "font-family:var(--font-ui)'>Tus contraseñas base</div>",
            unsafe_allow_html=True,
        )

        with st.container(border=True):
            st.markdown("<div style='margin-bottom:4px'></div>", unsafe_allow_html=True)
            st.markdown(
                "<div style='font-size:13px;font-weight:600;color:var(--fog);"
                "margin-bottom:8px;font-family:var(--font-ui)'>"
                "Introduce tu contraseña original</div>",
                unsafe_allow_html=True,
            )
            original = st.text_input(
                "Contraseña original",
                placeholder="Escribe o pega tu contraseña…",
                type="password",
                key="transformer_input",
                label_visibility="collapsed",
            )

            st.divider()

            if original:
                h_orig = evaluate(original)
                st.markdown(
                    _current_state_card(h_orig.score, h_orig.level, dark),
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    "<div style='padding:12px 14px;"
                    "background:var(--surface-2);border:1px dashed var(--border);"
                    "border-radius:10px;text-align:center;"
                    "color:var(--ash);font-size:13px;font-family:var(--font-ui)'>"
                    "El estado aparecerá aquí</div>",
                    unsafe_allow_html=True,
                )

    # ═══════════════════════════════════════════════════════════════════════
    # PANEL 2 — Elige un estilo + CTA
    # ═══════════════════════════════════════════════════════════════════════
    with col_center:
        st.markdown(
            "<div style='font-size:11px;font-weight:700;color:var(--signal);"
            "text-transform:uppercase;letter-spacing:1px;margin-bottom:6px;"
            "font-family:var(--font-ui)'>Elige un estilo</div>",
            unsafe_allow_html=True,
        )

        with st.container(border=True):
            # Segmented control via st.radio con CSS styling
            style_key = st.radio(
                "Estilo",
                options=list(STYLES.keys()),
                format_func=lambda k: STYLES[k]["label"],
                horizontal=True,
                label_visibility="collapsed",
                key="transformer_style",
            )

            # Description box — compact
            desc = STYLES[style_key]["description"]
            signal = "var(--signal)"
            st.markdown(
                f"<div style='background:var(--signal-bg);border:1px solid var(--border);"
                f"border-radius:8px;padding:10px 12px;font-size:13px;color:{signal};"
                f"line-height:1.5;font-family:var(--font-ui);margin:10px 0'>"
                f"{desc}</div>",
                unsafe_allow_html=True,
            )

            # CTA — full-width primary button
            _has_input = bool(st.session_state.get("transformer_input", ""))
            transform_clicked = st.button(
                "Transformar",
                type="primary",
                use_container_width=True,
                disabled=not _has_input,
                key="btn_transform",
            )

    # ═══════════════════════════════════════════════════════════════════════
    # PANEL 3 — Resultado
    # ═══════════════════════════════════════════════════════════════════════
    with col_right:
        st.markdown(
            "<div style='font-size:11px;font-weight:700;color:var(--signal);"
            "text-transform:uppercase;letter-spacing:1px;margin-bottom:6px;"
            "font-family:var(--font-ui)'>Resultado</div>",
            unsafe_allow_html=True,
        )

        # Leer el valor actual del input (persiste en session_state)
        original_val = st.session_state.get("transformer_input", "")

        if not original_val:
            st.markdown(
                "<div style='background:var(--surface);border:1px dashed var(--border);"
                "border-radius:14px;padding:3rem 1.5rem;text-align:center;"
                "color:var(--fog);font-size:14px;font-family:var(--font-ui);"
                "line-height:1.6'>"
                "Escribe una contraseña<br>"
                "<span style='font-size:12px;color:var(--ash)'>para ver el resultado aquí</span>"
                "</div>",
                unsafe_allow_html=True,
            )
        else:
            previews = {k: transform(original_val, k) for k in STYLES}
            selected_result = previews[style_key]
            h_orig   = evaluate(original_val)
            h_result = evaluate(selected_result)
            delta    = h_result.score - h_orig.score

            # ── Tarjeta de resultado ──────────────────────────────────────
            st.markdown(
                _result_card(h_result.score, h_result.level, dark),
                unsafe_allow_html=True,
            )

            # ── Comparación de scores ─────────────────────────────────────
            _c.html(
                _score_comparison_html(
                    h_orig.score, h_orig.level,
                    h_result.score, h_result.level,
                    dark
                ),
                height=135, scrolling=False,
            )

            # ── Contraseña transformada + Copiar ─────────────────────────
            # Header label
            st.markdown(
                "<div style='font-size:11px;font-weight:600;color:var(--fog);"
                "text-transform:uppercase;letter-spacing:0.5px;margin:8px 0 4px 0;"
                "font-family:var(--font-ui)'>Contraseña Transformada</div>",
                unsafe_allow_html=True,
            )
            # st.code provides the native copy button (clipboard icon)
            st.code(selected_result, language=None)

            if transform_clicked:
                st.success(
                    f"Contraseña transformada con **{STYLES[style_key]['label']}**."
                    " Cópiala arriba."
                )

            # ── Comparativa de los 3 estilos (siempre visible, compacta) ─
            st.markdown(
                "<div style='font-size:11px;font-weight:600;color:var(--fog);"
                "text-transform:uppercase;letter-spacing:0.5px;margin:10px 0 6px 0;"
                "font-family:var(--font-ui)'>Comparar estilos</div>",
                unsafe_allow_html=True,
            )
            _c.html(
                _compare_grid_html(previews, style_key, dark),
                height=130, scrolling=False,
            )