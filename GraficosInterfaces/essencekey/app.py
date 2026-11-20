"""
app.py — EssenceKey
Punto de entrada. Gestiona sesión (clave maestra) y navegación.

Sprint 6: UX Final — sidebar pulido, lock screen mejorada, CSS global.
Redesign: Things/Destiny design system — dark mode default, light mode toggle.
"""

import streamlit as st
import streamlit.components.v1 as _components

# ─── Configuración de página ──────────────────────────────────────────────────
st.set_page_config(
    page_title="EssenceKey",
    page_icon=":lock:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Theme state (dark = default) ─────────────────────────────────────────────
if "ek_theme" not in st.session_state:
    st.session_state.ek_theme = "dark"

_DARK = st.session_state.ek_theme == "dark"

# ─── CSS global — Things / Destiny design system ──────────────────────────────
st.markdown(f"""
<style>
/* ══════════════════════════════════════════════════════
   DESIGN TOKENS
   ══════════════════════════════════════════════════════ */
:root {{
  /* Typography */
  --font-ui: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont,
             "Segoe UI", Roboto, sans-serif;
  --text-caption:    13px; --leading-caption:    1.4;
  --text-body:       15px; --leading-body:       1.6;
  --text-subheading: 18px; --leading-subheading: 1.3;
  --text-heading-sm: 20px; --leading-heading-sm: 1.25;
  --text-heading:    24px; --leading-heading:    1.2;
  --text-display:    36px; --leading-display:    1.2;
  --fw-regular:  400;
  --fw-semibold: 600;
  --fw-bold:     700;
  --fw-extrabold:800;

  /* Spacing */
  --sp-4: 4px; --sp-8: 8px; --sp-12: 12px; --sp-16: 16px;
  --sp-20: 20px; --sp-24: 24px; --sp-28: 28px;
  --sp-36: 36px; --sp-40: 40px; --sp-80: 80px;

  /* Radii */
  --r-sm: 3px; --r-md: 6px; --r-xl: 12.8px;
  --r-card: 18px; --r-play: 9999px;

  /* Shadow */
  --shadow-card: 0 2px 8px rgba(0,0,0,0.18), 0 0 2px rgba(0,0,0,0.12);

  /* ── DARK MODE (default) ── */
  --canvas:     #121417;
  --surface:    #1c1f24;
  --surface-2:  #23272e;
  --border:     #2d323b;
  --ink:        #f0f2f5;
  --ink-2:      #c8cdd4;
  --fog:        #9ba1a6;
  --ash:        #6b7280;
  --signal:     #4f91fb;
  --signal-dim: #2576eb;
  --signal-bg:  rgba(79,145,251,0.12);
  --danger:     #ef4444;
  --danger-bg:  rgba(239,68,68,0.12);
  --danger-border: rgba(239,68,68,0.35);
  --warn:       #f59e0b;
  --warn-bg:    rgba(245,158,11,0.12);
  --warn-border: rgba(245,158,11,0.35);
  --ok:         #34d399;
  --ok-bg:      rgba(52,211,153,0.10);
  --ok-border:  rgba(52,211,153,0.30);
  --scrollbar-track: #0f1115;
  --scrollbar-thumb: #2d323b;
  --card-bar-bg: rgba(255,255,255,0.08);
}}

{"" if not _DARK else """
/* ══════════════════════════════════════════════════════
   DARK MODE — overrides de Streamlit/BaseWeb
   (config.toml usa base=light; aquí se fuerza el oscuro)
   Regla de oro: usar tokens var(--…) y NO pisar los colores
   inline de badges/estados (por eso no se toca span/div global).
   ══════════════════════════════════════════════════════ */

/* app shell */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewBlockContainer"],
[data-testid="stMain"],
[data-testid="stBottom"],
header[data-testid="stHeader"] {
  background-color: var(--canvas) !important;
  color: var(--ink) !important;
}

/* texto: solo párrafos/listas/tablas de markdown y títulos.
   Los <span>/<div> con color propio (badges, niveles, logo) se respetan. */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] td,
[data-testid="stMarkdownContainer"] th { color: var(--ink) !important; }
h1, h2, h3, h4 { color: var(--ink) !important; }
[data-testid="stCaptionContainer"] p { color: var(--fog) !important; }
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label { color: var(--fog) !important; }

/* texto dentro de botones: hereda del botón (primary blanco, secondary fog→signal) */
div.stButton > button p,
div.stFormSubmitButton > button p { color: inherit !important; }

/* sidebar */
[data-testid="stSidebar"],
[data-testid="stSidebarContent"] {
  background: var(--surface) !important;
  border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: var(--fog) !important; }

/* inputs */
[data-testid="stTextInput"] input,
[data-testid="stTextAreaInput"] textarea,
[data-testid="stPasswordInput"] input {
  background: var(--surface) !important;
  color:      var(--ink) !important;
  border:     1px solid var(--border) !important;
}
[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextAreaInput"] textarea::placeholder,
[data-testid="stPasswordInput"] input::placeholder {
  color: var(--ash) !important;
  opacity: 1 !important;
}

/* BaseWeb select / input wrappers */
[data-baseweb="select"] div,
[data-baseweb="select"] input,
[data-baseweb="input"] div,
[data-baseweb="input"] input {
  background-color: var(--surface) !important;
  color:            var(--ink) !important;
  border-color:     var(--border) !important;
}
[data-baseweb="select"] svg { fill: var(--fog) !important; }

/* popover / lista desplegable (una sola definición, todas las capas) */
[data-baseweb="popover"],
[data-baseweb="popover"] > div,
[data-baseweb="popover"] > div > div,
[data-baseweb="popover"] [role="listbox"],
[data-baseweb="popover"] ul,
[data-baseweb="menu"],
[data-baseweb="menu"] ul,
[data-baseweb="menu"] [role="listbox"] {
  background: var(--surface) !important;
  border: 1px solid var(--border) !important;
  border-radius: 10px !important;
  box-shadow: 0 8px 24px rgba(0,0,0,0.45) !important;
}
[data-baseweb="popover"] li,
[data-baseweb="popover"] [role="option"],
[data-baseweb="menu"] li,
[data-baseweb="menu"] [role="option"],
[data-baseweb="option"] {
  background: var(--surface) !important;
  color:      var(--ink) !important;
}
[data-baseweb="popover"] li:hover,
[data-baseweb="popover"] [role="option"]:hover,
[data-baseweb="menu"] li:hover,
[data-baseweb="menu"] [role="option"]:hover,
[data-baseweb="option"]:hover,
[data-baseweb="popover"] [aria-selected="true"],
[data-baseweb="menu"] [aria-selected="true"] {
  background: rgba(79,145,251,0.15) !important;
  color:      var(--signal) !important;
}

/* modal / dialog */
div[role="dialog"],
[data-baseweb="modal"] [data-baseweb="block"] {
  background-color: var(--surface) !important;
  border: 1px solid var(--border) !important;
  border-radius: 18px !important;
}
div[role="dialog"] h1,
div[role="dialog"] h2,
div[role="dialog"] h3,
div[role="dialog"] p,
div[role="dialog"] label { color: var(--ink) !important; }
div[role="dialog"] input,
div[role="dialog"] textarea {
  background:   var(--surface-2) !important;
  color:        var(--ink) !important;
  border-color: var(--border) !important;
}

/* botones secundarios — selector descendiente: también alcanza los que llevan help=
   (Streamlit los envuelve en un contenedor de tooltip y el '>' del CSS base falla) */
.stApp div.stButton button[kind="secondary"],
.stApp div.stFormSubmitButton button[kind="secondary"] {
  background:    transparent !important;
  color:         var(--fog) !important;
  border:        1px solid var(--border) !important;
  border-radius: var(--r-md) !important;
}
.stApp div.stButton button[kind="secondary"]:hover,
.stApp div.stFormSubmitButton button[kind="secondary"]:hover {
  border-color: var(--signal) !important;
  color:        var(--signal) !important;
}
.stApp [data-testid="stSidebar"] div.stButton button[kind="secondary"] {
  background: var(--surface-2) !important;
  color:      var(--ink-2) !important;
}
.stApp [data-testid="stSidebar"] div.stButton button[kind="secondary"]:hover {
  background:   var(--signal-bg) !important;
  color:        var(--signal) !important;
  border-color: var(--signal) !important;
}

/* tooltips (help=) — fondo oscuro; antes quedaban blancos con texto blanco */
[data-testid="stTooltipContent"],
[data-testid="stTooltipContent"] *,
[role="tooltip"],
[role="tooltip"] * {
  background-color: var(--surface-2) !important;
  color:            var(--ink) !important;
}
[data-testid="stTooltipContent"] {
  border: 1px solid var(--border) !important;
  border-radius: var(--r-md) !important;
}

/* radio: el círculo sin seleccionar quedaba como disco blanco */
[data-baseweb="radio"][aria-checked="false"] > div:first-child {
  background-color: transparent !important;
  border: 2px solid var(--ash) !important;
}

/* listas desplegables y diálogos por rol ARIA (independiente de BaseWeb) */
[role="listbox"],
[role="listbox"] * {
  background-color: var(--surface) !important;
  color:            var(--ink) !important;
  border-color:     var(--border) !important;
}
[role="option"]:hover,
[role="option"][aria-selected="true"],
[role="listbox"] *:hover {
  background-color: rgba(79,145,251,0.15) !important;
  color:            var(--signal) !important;
}
[role="dialog"],
[data-testid="stDialog"] [role="dialog"] > div,
[data-testid="stDialog"] [role="dialog"] > div > div {
  background-color: var(--surface) !important;
  color:            var(--ink) !important;
}
[data-testid="stSelectbox"] [role="combobox"],
[data-testid="stSelectbox"] [role="combobox"] * {
  background-color: var(--surface) !important;
  color:            var(--ink) !important;
}

/* botón X del diálogo: antes casi invisible */
[role="dialog"] button[aria-label="Close"],
[data-testid="stDialog"] button[aria-label="Close"],
[data-testid="stDialog"] [role="dialog"] > button {
  color: var(--ink) !important;
  opacity: 1 !important;
  background: var(--surface-2) !important;
  border: 1px solid var(--border) !important;
  border-radius: 8px !important;
}
[role="dialog"] button[aria-label="Close"] *,
[data-testid="stDialog"] button[aria-label="Close"] *,
[data-testid="stDialog"] [role="dialog"] > button * {
  color: var(--ink) !important;
  fill: var(--ink) !important;
  opacity: 1 !important;
}
[role="dialog"] button[aria-label="Close"]:hover,
[data-testid="stDialog"] button[aria-label="Close"]:hover,
[data-testid="stDialog"] [role="dialog"] > button:hover {
  background: var(--signal-bg) !important;
  border-color: var(--signal) !important;
}

/* alertas (st.info / success / warning / error) — tintes oscuros */
[data-baseweb="notification"][kind="info"]    { background: var(--signal-bg) !important; }
[data-baseweb="notification"][kind="success"] { background: var(--ok-bg)     !important; }
[data-baseweb="notification"][kind="warning"] { background: var(--warn-bg)   !important; }
[data-baseweb="notification"][kind="error"]   { background: var(--danger-bg) !important; }
"""}

{"" if _DARK else """
/* ══════════════════════════════════════════════════════
   LIGHT MODE — token overrides + full Streamlit component fixes
   ══════════════════════════════════════════════════════ */
:root {
  --canvas:     #f2f5f7;
  --surface:    #ffffff;
  --surface-2:  #f0f2f4;
  --border:     #dfe3e8;
  --ink:        #303336;
  --ink-2:      #55606e;
  --fog:        #838b96;
  --ash:        #9299a4;
  --signal:     #2576eb;
  --signal-dim: #1a5fb8;
  --signal-bg:  rgba(37,118,235,0.08);
  --danger:     #dc2626;
  --danger-bg:  rgba(220,38,38,0.07);
  --danger-border: rgba(220,38,38,0.25);
  --warn:       #d97706;
  --warn-bg:    rgba(217,119,6,0.08);
  --warn-border: rgba(217,119,6,0.25);
  --ok:         #059669;
  --ok-bg:      rgba(5,150,105,0.07);
  --ok-border:  rgba(5,150,105,0.25);
  --scrollbar-track: #e8ecf0;
  --scrollbar-thumb: #c4cad2;
  --card-bar-bg: rgba(0,0,0,0.07);
  --shadow-card: 0 2px 8px rgba(0,0,0,0.06), 0 0 2px rgba(0,0,0,0.04);
}

/* ── canvas & app shell ── */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewBlockContainer"],
[data-testid="stMain"],
[data-testid="stHeader"],
[data-testid="stBottom"],
header[data-testid="stHeader"] {
  background-color: #f2f5f7 !important;
  color: #303336 !important;
}

/* ── all text to dark ink ── */
p, span, div, li, label, td, th, a,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] span,
[data-testid="stMarkdownContainer"] div {
  color: #303336 !important;
}

/* ── headings ── */
h1, h2, h3, h4,
[data-testid="stHeadingWithActionElements"] h1,
[data-testid="stHeadingWithActionElements"] h2,
[data-testid="stHeadingWithActionElements"] h3 {
  color: #303336 !important;
}

/* ── captions ── */
[data-testid="stCaptionContainer"] p {
  color: #838b96 !important;
}

/* ── sidebar ── */
[data-testid="stSidebar"],
[data-testid="stSidebarContent"] {
  background: #ffffff !important;
  border-right: 1px solid #dfe3e8 !important;
}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] label {
  color: #55606e !important;
}

/* ── inputs & textareas ── */
[data-testid="stTextInput"] input,
[data-testid="stTextAreaInput"] textarea,
[data-testid="stPasswordInput"] input {
  background:    #ffffff !important;
  color:         #303336 !important;
  border:        1px solid #dfe3e8 !important;
  border-radius: 6px !important;
}
[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextAreaInput"] textarea::placeholder,
[data-testid="stPasswordInput"] input::placeholder {
  color: #8e9196 !important;
  opacity: 1 !important;
}

/* ── BaseWeb select / dropdown ── */
[data-baseweb="select"] > div,
[data-baseweb="select"] div[class*="ValueContainer"],
[data-baseweb="select"] div[class*="SingleValue"],
[data-baseweb="select"] div[class*="Placeholder"],
[data-baseweb="select"] div[class*="InputContainer"],
[data-baseweb="input"] div,
[data-baseweb="input"] input {
  background-color: #ffffff !important;
  color:            #303336 !important;
  border-color:     #dfe3e8 !important;
}
[data-baseweb="select"] svg,
[data-baseweb="select"] div[class*="IconsContainer"] svg {
  fill: #55606e !important;
  color: #55606e !important;
}
/* dropdown option list */
[data-baseweb="popover"] [role="listbox"],
[data-baseweb="popover"] ul,
[data-baseweb="menu"] ul,
[data-baseweb="menu"] {
  background-color: #ffffff !important;
  border: 1px solid #dfe3e8 !important;
  border-radius: 8px !important;
  box-shadow: 0 4px 16px rgba(0,0,0,0.10) !important;
}
[data-baseweb="popover"] li,
[data-baseweb="popover"] [role="option"],
[data-baseweb="menu"] li,
[data-baseweb="menu"] [role="option"] {
  background-color: #ffffff !important;
  color:            #303336 !important;
}
[data-baseweb="popover"] li:hover,
[data-baseweb="popover"] [role="option"]:hover,
[data-baseweb="menu"] li:hover,
[data-baseweb="menu"] [role="option"]:hover,
[data-baseweb="popover"] [aria-selected="true"],
[data-baseweb="menu"] [aria-selected="true"] {
  background-color: rgba(37,118,235,0.08) !important;
  color:            #2576eb !important;
}

/* ── bordered containers ── */
[data-testid="stVerticalBlockBorderWrapper"] {
  background: #ffffff !important;
  border:     1px solid #dfe3e8 !important;
  box-shadow: 0 2px 8px rgba(0,0,0,0.06), 0 0 2px rgba(0,0,0,0.04) !important;
}

/* ── metric cards ── */
[data-testid="stMetric"] {
  background: #ffffff !important;
  border:     1px solid #dfe3e8 !important;
  box-shadow: 0 2px 8px rgba(0,0,0,0.06) !important;
}
[data-testid="stMetricValue"] { color: #303336 !important; }
[data-testid="stMetricLabel"] { color: #838b96 !important; }

/* ── secondary buttons (×, ↩ action buttons in table) ── */
div.stButton > button[kind="secondary"],
div.stFormSubmitButton > button[kind="secondary"] {
  background:   #eef0f3 !important;
  color:        #303336 !important;
  border:       1px solid #dfe3e8 !important;
  border-radius: 6px !important;
}
div.stButton > button[kind="secondary"]:hover,
div.stFormSubmitButton > button[kind="secondary"]:hover {
  background:   #e2e6ea !important;
  border-color: #2576eb !important;
  color:        #2576eb !important;
}

/* ── expanders ── */
[data-testid="stExpander"] {
  background: #ffffff !important;
  border:     1px solid #dfe3e8 !important;
}
[data-testid="stExpander"] summary {
  color: #303336 !important;
}

/* ── code blocks ── */
[data-testid="stCode"] pre,
[data-testid="stCode"] code {
  background:   #f0f2f4 !important;
  color:        #303336 !important;
  border:       1px solid #dfe3e8 !important;
  border-radius: 6px !important;
}

/* ── dataframe / st.dataframe ── */
[data-testid="stDataFrame"] iframe,
[data-testid="stDataFrame"] canvas {
  background: #ffffff !important;
}

/* ── alerts/info/success/warning/error ── */
[data-testid="stAlert"] {
  border-radius: 8px !important;
}
[data-baseweb="notification"][kind="info"]    { background: rgba(37,118,235,0.07) !important; }
[data-baseweb="notification"][kind="success"] { background: rgba(5,150,105,0.07)  !important; }
[data-baseweb="notification"][kind="warning"] { background: rgba(217,119,6,0.08)  !important; }
[data-baseweb="notification"][kind="error"]   { background: rgba(220,38,38,0.07)  !important; }

/* ── st.dialog / modal ── */
[data-testid="stDialog"],
[data-testid="stModal"],
div[role="dialog"] {
  background-color: #ffffff !important;
  color:            #303336 !important;
  border-radius:    18px !important;
  border:           1px solid #dfe3e8 !important;
  box-shadow:       0 8px 32px rgba(0,0,0,0.12) !important;
}
div[role="dialog"] h1,
div[role="dialog"] h2,
div[role="dialog"] h3,
div[role="dialog"] p,
div[role="dialog"] span,
div[role="dialog"] label {
  color: #303336 !important;
}
div[role="dialog"] input,
div[role="dialog"] textarea {
  background:   #ffffff !important;
  color:        #303336 !important;
  border-color: #dfe3e8 !important;
}
/* modal backdrop */
[data-baseweb="modal"] > div:first-child {
  background: rgba(0,0,0,0.25) !important;
}
/* modal inner panel */
[data-baseweb="modal"] [data-baseweb="block"] {
  background: #ffffff !important;
  border-radius: 18px !important;
}

/* ── table rows — alternating ── */
[data-testid="stHorizontalBlock"] > div:nth-child(even) {
  background: #f8fafc !important;
  border-radius: 6px !important;
}

/* ── card bar bg in light mode ── */
.ek-card-bar-bg {
  background: rgba(0,0,0,0.07) !important;
}

/* ── pill labels ── */
.ek-card-pill {
  background: #eef0f3 !important;
  color:      #55606e !important;
  border:     1px solid #dfe3e8 !important;
}
.ek-inactive-pill {
  background: #eef0f3 !important;
  color:      #55606e !important;
}

/* ── st.info / success / warning / error text ── */
[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
  color: inherit !important;
}

/* ── checkbox ── */
[data-testid="stCheckbox"] label p {
  color: #55606e !important;
}

/* ── radio labels ── */
[data-testid="stRadio"] label p,
[data-testid="stRadio"] label span {
  color: #55606e !important;
}

/* ── dividers ── */
hr { border-color: #dfe3e8 !important; }

/* ── diálogo de detalle (modo claro): fondo blanco, sin paneles a rayas ── */
[role="dialog"],
[data-testid="stDialog"] [role="dialog"] > div,
[data-testid="stDialog"] [role="dialog"] > div > div {
  background-color: #ffffff !important;
}
/* la regla de filas alternas es para la tabla de Permisos; aquí creaba
   paneles de otro tono (columna "Seguridad", "Estado") */
[role="dialog"] [data-testid="stHorizontalBlock"] > div:nth-child(even),
[data-testid="stDialog"] [data-testid="stHorizontalBlock"] > div:nth-child(even) {
  background: transparent !important;
}
/* cajas de usuario/contraseña con borde visible sobre el fondo blanco */
[role="dialog"] [data-testid="stCode"] pre,
[role="dialog"] [data-testid="stCode"] code,
[data-testid="stDialog"] [data-testid="stCode"] pre,
[data-testid="stDialog"] [data-testid="stCode"] code {
  background: #f2f5f7 !important;
  border-color: #cfd6de !important;
  color: #1f2933 !important;
}
/* chips de categoría / estado / fechas: azul legible en vez de verde pálido */
[role="dialog"] [data-testid="stMarkdownContainer"] code,
[data-testid="stDialog"] [data-testid="stMarkdownContainer"] code {
  color: #1a5fb8 !important;
  background: #eaf1fd !important;
  border: 1px solid #cddcf5 !important;
  border-radius: 6px !important;
  padding: 2px 8px !important;
  font-weight: 600 !important;
}

/* ── botón primario: texto blanco (antes quedaba gris oscuro sobre azul) ── */
div.stButton button[kind="primary"] p,
div.stFormSubmitButton button[kind="primary"] p {
  color: #ffffff !important;
}
"""}

/* ══════════════════════════════════════════════════════
   RESET & BASE
   ══════════════════════════════════════════════════════ */
html, body {{
    color-scheme: {"dark" if _DARK else "light"};
}}
#MainMenu {{ visibility: hidden; }}
footer     {{ visibility: hidden; }}
/* NO ocultamos header — contiene el botón de colapsar sidebar */
.stDeployButton {{ display: none; }}

/* Ocultar solo el contenido del header nativo (toolbar de Streamlit)
   pero dejar visible el botón de colapsar sidebar */
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] {{
    display: none !important;
}}

/* Force canvas background on the outermost Streamlit layer */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewBlockContainer"] {{
    background-color: var(--canvas) !important;
    font-family: var(--font-ui) !important;
}}

/* Main content area */
[data-testid="stMain"] {{
    background-color: var(--canvas) !important;
}}

/* ══════════════════════════════════════════════════════
   SCROLLBAR
   ══════════════════════════════════════════════════════ */
::-webkit-scrollbar {{ width: 5px; height: 5px; }}
::-webkit-scrollbar-track {{ background: var(--scrollbar-track); }}
::-webkit-scrollbar-thumb {{
    background: var(--scrollbar-thumb);
    border-radius: var(--r-sm);
}}
::-webkit-scrollbar-thumb:hover {{ background: var(--signal); }}

/* ══════════════════════════════════════════════════════
   SIDEBAR  — floating nav, no heavy fill
   ══════════════════════════════════════════════════════ */
[data-testid="stSidebar"] {{
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}}
[data-testid="stSidebar"] section {{
    padding-top: var(--sp-20) !important;
}}

/* Nav radio items */
[data-testid="stSidebar"] [data-testid="stRadio"] label {{
    font-family: var(--font-ui) !important;
    font-size:   var(--text-body) !important;
    font-weight: var(--fw-regular) !important;
    color:       var(--fog) !important;
    padding:     6px 10px !important;
    border-radius: var(--r-md) !important;
    transition:  background 0.12s, color 0.12s !important;
    cursor: pointer !important;
}}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {{
    background: var(--signal-bg) !important;
    color:      var(--signal) !important;
}}
[data-testid="stSidebar"] [data-testid="stRadio"] [aria-checked="true"] + label,
[data-testid="stSidebar"] [data-testid="stRadio"] label[data-checked="true"] {{
    color: var(--signal) !important;
    font-weight: var(--fw-semibold) !important;
}}

/* Sidebar divider */
[data-testid="stSidebar"] hr {{
    border-color: var(--border) !important;
    margin: var(--sp-16) 0 !important;
}}

/* ── EK Logo ── */
.ek-logo {{
    font-family: var(--font-ui);
    font-size:   var(--text-heading-sm);
    font-weight: var(--fw-extrabold);
    color:       var(--signal);
    letter-spacing: 0.5px;
    line-height: 1.2;
}}
.ek-tagline {{
    font-family: var(--font-ui);
    font-size:   var(--text-caption);
    color:       var(--ash);
    margin-bottom: var(--sp-20);
    letter-spacing: 0.8px;
    text-transform: uppercase;
    line-height: var(--leading-caption);
}}

/* ── UX law badge ── */
.ek-ux-badge {{
    margin-top: var(--sp-16);
    padding: 10px 12px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: var(--r-md);
    font-size: var(--text-caption);
    color: var(--ash);
    line-height: var(--leading-body);
}}
.ek-ux-badge strong {{
    color: var(--signal);
    font-weight: var(--fw-semibold);
}}

/* ── Vault summary ── */
.ek-vault-summary {{
    font-size: var(--text-caption);
    color: var(--fog);
    line-height: var(--leading-body);
    margin-bottom: var(--sp-8);
}}

/* ══════════════════════════════════════════════════════
   TYPOGRAPHY — global overrides
   ══════════════════════════════════════════════════════ */
h1, h2, h3 {{
    font-family: var(--font-ui) !important;
    color:       var(--ink) !important;
    line-height: var(--leading-heading) !important;
}}
h1 {{ font-size: var(--text-display)    !important; font-weight: var(--fw-bold)      !important; }}
h2 {{ font-size: var(--text-heading)    !important; font-weight: var(--fw-bold)      !important; }}
h3 {{ font-size: var(--text-heading-sm) !important; font-weight: var(--fw-semibold)  !important; }}

p, li, span, div {{
    font-family: var(--font-ui) !important;
}}

/* Streamlit title / subheader */
[data-testid="stHeadingWithActionElements"] h1 {{
    font-size:   var(--text-heading) !important;
    font-weight: var(--fw-bold)      !important;
    color:       var(--ink)          !important;
    line-height: var(--leading-heading) !important;
}}
[data-testid="stHeadingWithActionElements"] h2 {{
    font-size:   var(--text-subheading) !important;
    font-weight: var(--fw-semibold)     !important;
    color:       var(--ink)             !important;
}}
[data-testid="stHeadingWithActionElements"] h3 {{
    font-size:   var(--text-heading-sm) !important;
    font-weight: var(--fw-semibold)     !important;
    color:       var(--ink)             !important;
}}
/* caption */
[data-testid="stCaptionContainer"] p {{
    font-size:   var(--text-caption) !important;
    color:       var(--fog)          !important;
    line-height: var(--leading-body) !important;
}}

/* ══════════════════════════════════════════════════════
   BUTTONS
   ══════════════════════════════════════════════════════ */
/* Primary */
div.stButton > button[kind="primary"],
div.stFormSubmitButton > button[kind="primary"] {{
    font-family:   var(--font-ui) !important;
    font-size:     var(--text-body)  !important;
    font-weight:   var(--fw-semibold) !important;
    background:    var(--signal)     !important;
    color:         #ffffff           !important;
    border:        none              !important;
    border-radius: var(--r-md)       !important;
    padding:       10px 20px         !important;
    transition:    background 0.15s, transform 0.1s !important;
    letter-spacing: 0.2px;
}}
div.stButton > button[kind="primary"]:hover,
div.stFormSubmitButton > button[kind="primary"]:hover {{
    background: var(--signal-dim) !important;
    transform:  translateY(-1px)  !important;
}}

/* Secondary */
div.stButton > button[kind="secondary"],
div.stFormSubmitButton > button[kind="secondary"] {{
    font-family:   var(--font-ui) !important;
    font-size:     var(--text-body) !important;
    font-weight:   var(--fw-regular) !important;
    background:    transparent   !important;
    color:         var(--fog)    !important;
    border:        1px solid var(--border) !important;
    border-radius: var(--r-md)   !important;
    padding:       10px 20px     !important;
    transition:    border-color 0.15s, color 0.15s !important;
}}
div.stButton > button[kind="secondary"]:hover,
div.stFormSubmitButton > button[kind="secondary"]:hover {{
    border-color: var(--signal) !important;
    color:        var(--signal) !important;
}}

/* ══════════════════════════════════════════════════════
   INPUTS & FORMS
   ══════════════════════════════════════════════════════ */
[data-testid="stTextInput"] input,
[data-testid="stTextAreaInput"] textarea,
[data-testid="stSelectbox"] div[data-baseweb="select"] {{
    font-family:   var(--font-ui)   !important;
    font-size:     var(--text-body) !important;
    background:    var(--surface)   !important;
    border:        1px solid var(--border) !important;
    border-radius: var(--r-md)      !important;
    color:         var(--ink)       !important;
    transition:    border-color 0.15s, box-shadow 0.15s !important;
}}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextAreaInput"] textarea:focus {{
    border-color: var(--signal)                   !important;
    box-shadow:   0 0 0 3px var(--signal-bg)      !important;
    outline:      none                            !important;
}}
[data-testid="stTextInput"] label,
[data-testid="stSelectbox"] label {{
    font-size:   var(--text-caption) !important;
    font-weight: var(--fw-semibold)  !important;
    color:       var(--fog)          !important;
}}

/* ══════════════════════════════════════════════════════
   METRICS
   ══════════════════════════════════════════════════════ */
[data-testid="stMetric"] {{
    background:    var(--surface)  !important;
    border:        1px solid var(--border) !important;
    border-radius: var(--r-card)   !important;
    padding:       var(--sp-20) var(--sp-24) !important;
    box-shadow:    var(--shadow-card) !important;
}}
[data-testid="stMetricLabel"] {{
    font-size:   var(--text-caption) !important;
    font-weight: var(--fw-semibold)  !important;
    color:       var(--fog)          !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}}
[data-testid="stMetricValue"] {{
    font-size:   var(--text-heading) !important;
    font-weight: var(--fw-bold)      !important;
    color:       var(--ink)          !important;
}}

/* ══════════════════════════════════════════════════════
   DIVIDERS
   ══════════════════════════════════════════════════════ */
hr {{
    border-color: var(--border) !important;
    margin: var(--sp-24) 0      !important;
    border-width: 1px 0 0 0     !important;
}}

/* ══════════════════════════════════════════════════════
   ALERTS / NOTIFICATIONS
   ══════════════════════════════════════════════════════ */
[data-testid="stAlert"][data-baseweb="notification"] {{
    border-radius: var(--r-md) !important;
    font-size: var(--text-body) !important;
}}

/* ══════════════════════════════════════════════════════
   CONTAINERS / EXPANDERS
   ══════════════════════════════════════════════════════ */
[data-testid="stExpander"] {{
    background:    var(--surface) !important;
    border:        1px solid var(--border) !important;
    border-radius: var(--r-md)    !important;
}}
[data-testid="stExpander"] summary {{
    font-size:   var(--text-body)   !important;
    font-weight: var(--fw-semibold) !important;
    color:       var(--ink)         !important;
}}

/* ══════════════════════════════════════════════════════
   EXPANDER — ocultar ícono Material "arrow_right"
   data-testid exacto: "stExpanderIcon"
   ══════════════════════════════════════════════════════ */
[data-testid="stExpanderIcon"] {{
    display: none !important;
}}

/* También ocultar cualquier span Material Symbols en summary */
[data-testid="stExpander"] summary span {{
    font-size:   0 !important;
    width:       0 !important;
    overflow:    hidden !important;
    display:     inline-block !important;
    line-height: 0 !important;
}}

/* Excepto el texto del label — restaurar solo el p/span de texto */
[data-testid="stExpander"] summary [data-testid="stMarkdownContainer"] span,
[data-testid="stExpander"] summary [data-testid="stMarkdownContainer"] p {{
    font-size:   var(--text-body)   !important;
    color:       var(--ink)         !important;
    font-family: var(--font-ui)     !important;
    font-weight: var(--fw-semibold) !important;
    width:       auto               !important;
    overflow:    visible            !important;
    display:     inline             !important;
    line-height: 1.4                !important;
}}

/* Bordered container */
[data-testid="stVerticalBlockBorderWrapper"] {{
    border: 1px solid var(--border) !important;
    border-radius: var(--r-card)    !important;
    background: var(--surface)      !important;
    padding: var(--sp-24)           !important;
    box-shadow: var(--shadow-card)  !important;
}}

/* ══════════════════════════════════════════════════════
   DATAFRAME / TABLE
   ══════════════════════════════════════════════════════ */
[data-testid="stDataFrame"] {{
    border: 1px solid var(--border) !important;
    border-radius: var(--r-md) !important;
    overflow: hidden;
}}

/* ══════════════════════════════════════════════════════
   CODE BLOCKS
   ══════════════════════════════════════════════════════ */
[data-testid="stCode"] code,
[data-testid="stCode"] pre {{
    font-size:   var(--text-caption) !important;
    background:  var(--surface-2)    !important;
    border:      1px solid var(--border) !important;
    border-radius: var(--r-md)       !important;
    color:       var(--ink-2)        !important;
}}

/* ══════════════════════════════════════════════════════
   THEME TOGGLE BUTTON
   ══════════════════════════════════════════════════════ */
.ek-theme-toggle {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-family: var(--font-ui);
    font-size: var(--text-caption);
    font-weight: var(--fw-semibold);
    color: var(--fog);
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: var(--r-play);
    padding: 5px 14px;
    cursor: pointer;
    letter-spacing: 0.3px;
    user-select: none;
    transition: border-color 0.15s, color 0.15s;
}}
.ek-theme-toggle:hover {{
    border-color: var(--signal);
    color: var(--signal);
}}

/* Theme toggle — stays readable in both themes */
[data-testid="stSidebar"] div.stButton > button[kind="secondary"] {{
    min-height: 32px !important;
    padding: 6px 10px !important;
    background: var(--surface-2) !important;
    color: var(--ink-2) !important;
    border: 1px solid var(--border) !important;
}}
[data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover {{
    background: var(--signal-bg) !important;
    color: var(--signal) !important;
    border-color: var(--signal) !important;
}}

/* ══════════════════════════════════════════════════════
   CREDENTIAL CARD SYSTEM
   ══════════════════════════════════════════════════════ */
.ek-card {{
    background:    var(--surface);
    border:        1px solid var(--border);
    border-radius: var(--r-card);
    padding:       var(--sp-20) var(--sp-24);
    box-shadow:    var(--shadow-card);
    margin-bottom: var(--sp-8);
    transition:    border-color 0.15s, box-shadow 0.15s;
}}
.ek-card:hover {{
    border-color: var(--signal-dim);
    box-shadow:   0 4px 16px rgba(0,0,0,0.22), 0 0 2px rgba(0,0,0,0.12);
}}
.ek-card-site {{
    font-size:   var(--text-body);
    font-weight: var(--fw-semibold);
    color:       var(--ink);
    white-space:    nowrap;
    overflow:       hidden;
    text-overflow:  ellipsis;
}}
.ek-card-user {{
    font-size:  var(--text-caption);
    color:      var(--fog);
    margin-top: 2px;
    white-space:    nowrap;
    overflow:       hidden;
    text-overflow:  ellipsis;
}}
.ek-card-pill {{
    font-size:     var(--text-caption);
    color:         var(--ash);
    background:    var(--surface-2);
    border:        1px solid var(--border);
    border-radius: var(--r-play);
    padding:       2px 10px;
    white-space:   nowrap;
    flex-shrink:   0;
}}
.ek-card-bar-bg {{
    background:    var(--card-bar-bg);
    border-radius: var(--r-play);
    height:        4px;
    margin:        var(--sp-12) 0 var(--sp-8) 0;
    overflow:      hidden;
}}
.ek-card-footer {{
    display:         flex;
    align-items:     center;
    justify-content: space-between;
}}
.ek-card-level {{
    font-size:   var(--text-caption);
    font-weight: var(--fw-semibold);
    display:     inline-flex;
    align-items: center;
    gap:         5px;
}}
.ek-card-score {{
    font-size: var(--text-caption);
    color:     var(--ash);
}}
.ek-inactive-pill {{
    font-size:     var(--text-caption);
    color:         var(--ash);
    background:    var(--surface-2);
    border:        1px solid var(--border);
    border-radius: var(--r-play);
    padding:       1px 8px;
    margin-left:   8px;
    font-weight:   var(--fw-semibold);
}}

/* ══════════════════════════════════════════════════════
   BOTÓN DE VISIBILIDAD DEL INPUT PASSWORD
   aria-label exacto: "Show password" / "Hide password"
   (confirmado en TextInput.CoKAO1nq.js de Streamlit 1.63)
   ══════════════════════════════════════════════════════ */

/* Ocultar el texto "visibility" / "visibility_off" de Material Symbols
   dentro del botón — lo reemplazamos con CSS */
button[aria-label="Show password"] span,
button[aria-label="Hide password"] span {{
    font-size:   0 !important;
    color:       transparent !important;
    overflow:    hidden !important;
    width:       0 !important;
    display:     inline-block !important;
}}

/* Estilo base del botón de visibilidad */
button[aria-label="Show password"],
button[aria-label="Hide password"] {{
    background:    transparent !important;
    border:        none !important;
    width:         28px !important;
    height:        28px !important;
    min-width:     28px !important;
    padding:       0 !important;
    display:       inline-flex !important;
    align-items:   center !important;
    justify-content: center !important;
    cursor:        pointer !important;
    border-radius: var(--r-md) !important;
    transition:    background 0.15s !important;
    position:      relative !important;
}}
button[aria-label="Show password"]:hover,
button[aria-label="Hide password"]:hover {{
    background: var(--signal-bg) !important;
}}

/* Ícono SVG ojo — "Show password" estado cerrado */
button[aria-label="Show password"]::before {{
    content: '';
    display: block;
    width:   16px;
    height:  16px;
    background-color: var(--fog);
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/svg%3E");
    mask-image:         url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z'/%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3C/svg%3E");
    -webkit-mask-size: contain;
    mask-size:         contain;
    -webkit-mask-repeat: no-repeat;
    mask-repeat:         no-repeat;
    transition: background-color 0.15s;
}}
button[aria-label="Show password"]:hover::before {{
    background-color: var(--ink);
}}

/* Ícono SVG ojo tachado — "Hide password" estado abierto */
button[aria-label="Hide password"]::before {{
    content: '';
    display: block;
    width:   16px;
    height:  16px;
    background-color: var(--signal);
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24'/%3E%3Cline x1='1' y1='1' x2='23' y2='23'/%3E%3C/svg%3E");
    mask-image:         url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24'/%3E%3Cline x1='1' y1='1' x2='23' y2='23'/%3E%3C/svg%3E");
    -webkit-mask-size: contain;
    mask-size:         contain;
    -webkit-mask-repeat: no-repeat;
    mask-repeat:         no-repeat;
}}

/* ══════════════════════════════════════════════════════
   CHECKBOX label — solo texto limpio, sin SVG extra
   (el label ya tiene texto útil, no lo ocultamos)
   ══════════════════════════════════════════════════════ */
[data-testid="stCheckbox"] label p {{
    font-size:   var(--text-body) !important;
    color:       var(--fog)       !important;
    font-family: var(--font-ui)   !important;
}}

/* ══════════════════════════════════════════════════════
   SIDEBAR NAV — íconos SVG monocromáticos
   El radio label envuelve: [icono SVG] + texto
   ══════════════════════════════════════════════════════ */

/* Contenedor general del radio nav */
[data-testid="stSidebar"] [data-testid="stRadio"] > div {{
    display: flex;
    flex-direction: column;
    gap: 2px;
}}

/* Ícono SVG inline en nav — clase aplicada con st.markdown */
.ek-nav-icon {{
    display:       inline-block;
    width:         16px;
    height:        16px;
    margin-right:  8px;
    vertical-align: middle;
    background-color: var(--fog);
    -webkit-mask-size: contain;
    mask-size:         contain;
    -webkit-mask-repeat: no-repeat;
    mask-repeat:         no-repeat;
    transition: background-color 0.12s;
    flex-shrink: 0;
}}

/* ══════════════════════════════════════════════════════
   BOTONES DE ACCIÓN — íconos SVG vía mask
   ══════════════════════════════════════════════════════ */

/* Ícono genérico inline en HTML (usado en tarjetas) */
.ek-icon {{
    display:       inline-block;
    width:         14px;
    height:        14px;
    vertical-align: middle;
    background-color: currentColor;
    -webkit-mask-size: contain;
    mask-size:         contain;
    -webkit-mask-repeat: no-repeat;
    mask-repeat:         no-repeat;
}}

/* Variantes de íconos individuales */
.ek-icon-lock    {{ -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='3' y='11' width='18' height='11' rx='2' ry='2'/%3E%3Cpath d='M7 11V7a5 5 0 0 1 10 0v4'/%3E%3C/svg%3E"); mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='3' y='11' width='18' height='11' rx='2' ry='2'/%3E%3Cpath d='M7 11V7a5 5 0 0 1 10 0v4'/%3E%3C/svg%3E"); }}
.ek-icon-user    {{ -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2'/%3E%3Ccircle cx='12' cy='7' r='4'/%3E%3C/svg%3E"); mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2'/%3E%3Ccircle cx='12' cy='7' r='4'/%3E%3C/svg%3E"); }}
.ek-icon-globe   {{ -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='2' y1='12' x2='22' y2='12'/%3E%3Cpath d='M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z'/%3E%3C/svg%3E"); mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='2' y1='12' x2='22' y2='12'/%3E%3Cpath d='M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z'/%3E%3C/svg%3E"); }}

/* ══════════════════════════════════════════════════════
   SIDEBAR NAV ITEMS — etiquetas limpias
   ══════════════════════════════════════════════════════ */

[data-testid="stSidebar"] [data-testid="stRadio"] [data-testid="stMarkdownContainer"] p {{
    font-size:   var(--text-body)   !important;
    color:       var(--fog)         !important;
    font-weight: var(--fw-regular)  !important;
    font-family: var(--font-ui)     !important;
    line-height: 1.4                !important;
}}

/* ══════════════════════════════════════════════════════
   SIDEBAR — ocultar botón de colapsar completamente
   La sidebar siempre está visible, sin opción de cerrar
   ══════════════════════════════════════════════════════ */

/* Ocultar el botón de colapsar */
[data-testid="stSidebarCollapseButton"] {{
    display: none !important;
}}

/* Header sidebar sin padding extra */
[data-testid="stSidebarHeader"] {{
    background:    var(--surface) !important;
    border-bottom: none !important;
    padding:       0 !important;
    min-height:    0 !important;
}}

</style>
""", unsafe_allow_html=True)

# ── JS: forzar sidebar expandida al cargar ─────────────────────────────────────
_components.html("""
<script>
(function() {
    function expandSidebar() {
        // Buscar el botón de colapso/expansión de la sidebar
        var sidebar = document.querySelector('[data-testid="stSidebar"]');
        if (!sidebar) return false;

        // Si la sidebar está colapsada (aria-expanded=false), buscar el botón y clickearlo
        if (sidebar.getAttribute('aria-expanded') === 'false') {
            // Intentar el botón dentro de stSidebarCollapseButton
            var btn = document.querySelector('[data-testid="stSidebarCollapseButton"] button');
            if (btn) { btn.click(); return true; }
            // Fallback: cualquier botón dentro de stSidebarHeader
            var hdrBtn = document.querySelector('[data-testid="stSidebarHeader"] button');
            if (hdrBtn) { hdrBtn.click(); return true; }
        }
        return true;
    }

    // Intentar inmediatamente y con retries
    var tries = 0;
    var interval = setInterval(function() {
        if (expandSidebar() || ++tries > 20) clearInterval(interval);
    }, 150);
})();
</script>
""", height=0)

# ── JS (solo oscuro): red de seguridad para selects / listas / diálogos ───────
# Streamlit cambia el HTML interno entre versiones; si algún fondo sigue claro,
# lo oscurece. Solo toca fondos casi opacos y claros dentro de esos contenedores,
# así que no afecta tarjetas con fondos translúcidos ni el modo claro.
if _DARK:
    _components.html("""
<script>
(function() {
    var P = window.parent, doc = P.document;
    var SCOPE = '[data-testid="stSelectbox"], [data-testid="stMultiSelect"], ' +
                '[role="dialog"], [data-testid="stDialog"], [role="listbox"], ' +
                '[data-testid="stTextInput"], [data-testid="stPasswordInput"], ' +
                '[data-testid="stTextArea"], [data-testid="stNumberInput"]';
    function parse(c) {
        var m = c.match(/[\\d.]+/g) || [];
        return { r: +m[0], g: +m[1], b: +m[2], a: m.length > 3 ? +m[3] : 1 };
    }
    function lum(x) { return (0.2126 * x.r + 0.7152 * x.g + 0.0722 * x.b) / 255; }
    function fix() {
        doc.querySelectorAll(SCOPE).forEach(function(root) {
            var els = [root].concat(Array.prototype.slice.call(root.querySelectorAll('*')));
            els.forEach(function(el) {
                if (el.tagName === 'svg' || el.closest('svg') || el.tagName === 'BUTTON') return;
                var cs = P.getComputedStyle(el);
                var bg = parse(cs.backgroundColor);
                if (bg.a >= 0.9 && lum(bg) > 0.8) {
                    el.style.setProperty('background-color', '#1c1f24', 'important');
                }
                var bc = parse(cs.borderTopColor);
                if (parseFloat(cs.borderTopWidth) > 0 && bc.a >= 0.9 && lum(bc) > 0.8) {
                    el.style.setProperty('border-color', '#2d323b', 'important');
                }
                var fg = parse(cs.color);
                if (fg.a >= 0.9 && lum(fg) < 0.4 && el.children.length === 0 &&
                    el.textContent.trim() !== '') {
                    el.style.setProperty('color', '#f0f2f5', 'important');
                }
            });
        });
    }
    var t = null;
    function schedule() { if (t) return; t = P.requestAnimationFrame(function() { t = null; fix(); }); }
    fix();
    new P.MutationObserver(schedule).observe(doc.body, { childList: true, subtree: true });
})();
</script>
""", height=0)
else:
    _components.html("""
<script>
(function() {
    var P = window.parent, doc = P.document;
    function fix() {
        doc.querySelectorAll('[role="dialog"], [data-testid="stDialog"]').forEach(function(root) {
            var els = [root].concat(Array.prototype.slice.call(root.querySelectorAll('*')));
            els.forEach(function(el) {
                if (el.tagName === 'BUTTON' || el.tagName === 'INPUT' || el.closest('svg') ||
                    el.closest('[data-testid="stCode"]')) return;
                // solo el gris exacto del canvas (#f2f5f7) que rodea al contenido
                if (P.getComputedStyle(el).backgroundColor === 'rgb(242, 245, 247)') {
                    el.style.setProperty('background-color', '#ffffff', 'important');
                }
            });
        });
    }
    var t = null;
    function schedule() { if (t) return; t = P.requestAnimationFrame(function() { t = null; fix(); }); }
    fix();
    new P.MutationObserver(schedule).observe(doc.body, { childList: true, subtree: true });
})();
</script>
""", height=0)

# ─── Session state ─────────────────────────────────────────────────────────────
if "master_password" not in st.session_state:
    st.session_state.master_password = None
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False


# ─── Pantalla de desbloqueo ───────────────────────────────────────────────────
def show_lock_screen():
    # Theme toggle in top-right corner
    _toggle_col, _ = st.columns([6, 1])
    with _:
        _icon = "Claro" if _DARK else "Oscuro"
        if st.button(_icon, key="lock_theme_toggle"):
            st.session_state.ek_theme = "light" if _DARK else "dark"
            st.rerun()

    # Layout centrado
    _, center, _ = st.columns([1, 1.2, 1])

    with center:
        # Hero centrado — Things-style stack
        st.markdown(f"""
        <div style="
            text-align:center;
            padding:48px 0 32px 0;
            font-family:var(--font-ui);
        ">
            <!-- App icon badge -->
            <div style="
                display:inline-flex;
                align-items:center;
                justify-content:center;
                width:88px;height:88px;
                background:linear-gradient(135deg,#2576eb 0%,#4f91fb 100%);
                border-radius:22px;
                margin-bottom:20px;
                box-shadow:0 8px 24px rgba(37,118,235,0.35);
            ">
                <svg width="40" height="40" viewBox="0 0 24 24" fill="none"
                     stroke="white" stroke-width="2" stroke-linecap="round"
                     stroke-linejoin="round">
                  <rect x="3" y="11" width="18" height="11" rx="2" ry="2"/>
                  <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
                </svg>
            </div>
            <!-- Display heading -->
            <div style="
                font-size:var(--text-display);
                font-weight:var(--fw-bold);
                color:var(--ink);
                line-height:var(--leading-display);
                letter-spacing:-0.5px;
            ">EssenceKey</div>
            <!-- Body description -->
            <div style="
                font-size:var(--text-body);
                font-weight:var(--fw-regular);
                color:var(--fog);
                line-height:var(--leading-body);
                margin-top:8px;
                letter-spacing:0.3px;
            ">Gestor local · Cifrado AES-256 · Sin telemetría</div>
        </div>
        """, unsafe_allow_html=True)

        from core.storage import vault_exists

        if vault_exists():
            # ── Vault card ─────────────────────────────────────────────────────
            st.markdown("""
            <div style="
                background:var(--surface);
                border:1px solid var(--border);
                border-radius:var(--r-card);
                padding:24px 28px 20px 28px;
                box-shadow:var(--shadow-card);
                margin-bottom:12px;
                font-family:var(--font-ui);
            ">
                <div style="
                    font-size:var(--text-caption);
                    color:var(--fog);
                    text-align:center;
                    margin-bottom:16px;
                    letter-spacing:0.3px;
                ">Vault detectado — introduce tu contraseña maestra</div>
            </div>
            """, unsafe_allow_html=True)

            with st.form("form_unlock", clear_on_submit=False):
                pwd = st.text_input(
                    "Contraseña maestra",
                    type="password",
                    placeholder="Contraseña maestra…",
                    label_visibility="collapsed",
                )
                unlock = st.form_submit_button(
                    "Desbloquear",
                    use_container_width=True,
                    type="primary",
                )

            if unlock:
                if not pwd:
                    st.warning("Introduce tu contraseña maestra.")
                else:
                    try:
                        from core.storage import load_credentials
                        load_credentials(pwd)
                        st.session_state.master_password = pwd
                        st.session_state.authenticated = True
                        st.rerun()
                    except ValueError:
                        st.error("Contraseña incorrecta. Intenta de nuevo.")

        else:
            # ── Crear nuevo vault ──────────────────────────────────────────────
            st.markdown("""
            <div style="
                background:var(--signal-bg);
                border:1px solid var(--signal-dim);
                border-radius:var(--r-md);
                padding:12px 16px;
                font-size:var(--text-body);
                color:var(--signal);
                margin-bottom:16px;
                font-family:var(--font-ui);
            ">
                Primera vez aquí — crea tu contraseña maestra para empezar.
            </div>
            """, unsafe_allow_html=True)

            with st.form("form_create", clear_on_submit=False):
                pwd  = st.text_input("Nueva contraseña maestra", type="password",
                                     placeholder="Mínimo 8 caracteres…",
                                     label_visibility="collapsed")
                pwd2 = st.text_input("Confirmar contraseña", type="password",
                                     placeholder="Repite la contraseña…",
                                     label_visibility="collapsed")
                create = st.form_submit_button("Crear vault", type="primary",
                                               use_container_width=True)

            # Strength bar (outside form, updates on keypress)
            if pwd:
                from core.health_checker import evaluate
                h = evaluate(pwd)
                bar_color = {"insecure": "var(--danger)", "acceptable": "var(--warn)",
                             "strong": "var(--ok)"}[h.level]
                st.markdown(f"""
                <div style="
                    background:var(--surface-2);
                    border-radius:var(--r-play);
                    height:4px;margin:6px 0 6px 0;overflow:hidden;
                ">
                  <div style="width:{h.score}%;height:100%;
                              background:{bar_color};border-radius:var(--r-play)"></div>
                </div>
                <div style="font-size:var(--text-caption);color:{bar_color};margin-bottom:8px;
                            font-family:var(--font-ui)">
                    {h.label} — {h.score}/100
                </div>
                """, unsafe_allow_html=True)

            if create:
                if not pwd or len(pwd) < 8:
                    st.error("La contraseña debe tener al menos 8 caracteres.")
                elif pwd != pwd2:
                    st.error("Las contraseñas no coinciden.")
                else:
                    from core.storage import save_credentials, COLUMNS
                    import pandas as pd
                    save_credentials(pd.DataFrame(columns=COLUMNS), pwd)
                    st.session_state.master_password = pwd
                    st.session_state.authenticated = True
                    st.success("Vault creado. Bienvenido a EssenceKey.")
                    st.rerun()

        # Security footer
        st.markdown("""
        <div style="
            text-align:center;margin-top:24px;
            font-size:var(--text-caption);
            color:var(--ash);
            font-family:var(--font-ui);
            line-height:var(--leading-body);
        ">
            AES-256-GCM · PBKDF2 260 000 iter · Todo local, nada en la nube
        </div>
        """, unsafe_allow_html=True)


# ─── Navegación principal ──────────────────────────────────────────────────────
# SVG d-paths (Feather Icons, stroke-only, 24×24 viewBox)
_NAV_SVG = {
    "Panel principal": "M3 3h7v7H3zM14 3h7v7h-7zM14 14h7v7h-7zM3 14h7v7H3z",
    "Transformador": "M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z",
    "Permisos":      "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z",
    "Ghost Access":  "M12 2a9 9 0 0 0-9 9v7l3-3h1v1l-2 2h1v1l-2 2h12l-2-2h1v-1l-2-2h1v-1l3 3v-7a9 9 0 0 0-9-9zM9 10a1 1 0 1 1 0-2 1 1 0 0 1 0 2zm6 0a1 1 0 1 1 0-2 1 1 0 0 1 0 2z",
    "Vidas Salvadas":"M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z",
    "Asistente IA":  "M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z",
}

_NAV = [
    ("Panel principal", "Panel principal", "Miller · Fitts"),
    ("Transformador", "Transformador", "Hick · Von Restorff"),
    ("Permisos",      "Permisos",      "Fitts · Jakob"),
    ("Ghost Access",  "Ghost",         "Von Restorff"),
    ("Vidas Salvadas","Stats",         "Miller · Jakob"),
    ("Asistente IA",  "Asistente IA",  "Jakob · Hick"),
]

# SVG lock icon para el logo
_SVG_LOCK = "M19 11H5a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7a2 2 0 0 0-2-2zM7 11V7a5 5 0 0 1 10 0v4"


def _nav_icon_svg(key: str, size: int = 16) -> str:
    """Retorna un <svg> inline monocromático para el ítem de nav."""
    path = _NAV_SVG.get(key, "")
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        f'stroke-linejoin="round" style="vertical-align:middle;margin-right:8px;'
        f'flex-shrink:0;display:inline-block">'
        f'<path d="{path}"/></svg>'
    )


# ─── Alerta de seguridad al iniciar sesión ─────────────────────────────────────
def _go_to_dashboard():
    """Callback: cambia de página (solo se puede modificar 'main_nav' en un callback)."""
    st.session_state.main_nav = "Panel principal"


def _alert_icon_html() -> str:
    """Ícono animado de alerta (assets/alerta.webp, con fondo transparente) embebido en base64.
    Si el archivo no existe, la alerta funciona igual, solo que sin ícono."""
    import base64
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "alerta.webp")
    try:
        with open(path, "rb") as f:
            data = base64.b64encode(f.read()).decode("ascii")
    except OSError:
        return ""
    return (
        '<div style="text-align:center;margin:0 0 6px 0">'
        f'<img src="data:image/webp;base64,{data}" width="96" height="96" '
        'alt="Alerta de seguridad" style="display:inline-block"></div>'
    )


@st.dialog("Alerta de seguridad", width="medium")
def _security_alert_dialog(weak: list):
    """Ventana flotante: avisa de contraseñas inseguras. weak = [(sitio, score), ...]"""
    n = len(weak)
    plural = n != 1
    icon = _alert_icon_html()
    if icon:
        st.markdown(icon, unsafe_allow_html=True)
    st.error(
        f"Tienes {n} contraseña{'s' if plural else ''} insegura{'s' if plural else ''} "
        f"en tu vault. Tus cuentas podrían estar en peligro."
    )
    st.markdown(
        "Las contraseñas débiles o fáciles de adivinar son la puerta de entrada más "
        "común a un ataque: pueden romperse por fuerza bruta o por diccionario, y si "
        "se filtran en una brecha, un atacante puede acceder a tus cuentas sin que te enteres."
    )
    st.markdown("**Cuentas en riesgo:**")
    shown = weak[:5]
    st.markdown("\n".join(f"- **{site}** — {score}/100" for site, score in shown))
    if n > len(shown):
        st.caption(f"y {n - len(shown)} más.")
    st.markdown(
        "**Qué te recomendamos:** cambia estas claves por otras únicas de 12 o más "
        "caracteres (mayúsculas, minúsculas, números y símbolos). Puedes generar una "
        "aleatoria al editar la credencial o fortalecer la actual con el Transformador."
    )
    c_review, c_later = st.columns(2)
    with c_review:
        if st.button("Revisar ahora", type="primary", use_container_width=True,
                     key="sec_alert_review", on_click=_go_to_dashboard):
            st.rerun()
    with c_later:
        if st.button("Más tarde", use_container_width=True, key="sec_alert_later"):
            st.rerun()


def _maybe_show_security_alert(master_password: str):
    """Revisa el vault una sola vez por sesión (al iniciar sesión) y avisa si hay claves inseguras."""
    if st.session_state.get("security_alert_done"):
        return
    st.session_state.security_alert_done = True  # no se vuelve a mostrar en esta sesión
    try:
        from core.storage import load_credentials
        from core.health_checker import evaluate
        df = load_credentials(master_password)
    except Exception:
        return
    weak = []
    for _, row in df.iterrows():
        if str(row.get("active", "True")).lower() == "false":
            continue  # las revocadas ya no son un riesgo
        result = evaluate(str(row.get("password", "")))
        if result.level == "insecure":
            weak.append((str(row.get("site", "—")), result.score))
    if weak:
        weak.sort(key=lambda w: w[1])  # las más débiles primero
        _security_alert_dialog(weak)


def show_app():
    with st.sidebar:
        # ── Logo + theme toggle ────────────────────────────────────────────────
        logo_col, toggle_col = st.columns([5, 3])
        with logo_col:
            # Logo SVG lock monocromático + wordmark
            st.markdown(
                f'<div class="ek-logo">'
                f'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" '
                f'stroke="var(--signal)" stroke-width="2.2" stroke-linecap="round" '
                f'stroke-linejoin="round" style="vertical-align:middle;margin-right:6px">'
                f'<path d="{_SVG_LOCK}"/>'
                f'</svg>EssenceKey</div>'
                f'<div class="ek-tagline">Local · Cifrado · Seguro</div>',
                unsafe_allow_html=True,
            )
        with toggle_col:
            # Íconos SVG sol/luna para el toggle — monocromáticos
            _icon_sun  = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>'
            _icon_moon = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>'
            _toggle_label = "Claro" if _DARK else "Oscuro"
            _toggle_help  = "Cambiar a modo claro" if _DARK else "Cambiar a modo oscuro"
            if st.button(_toggle_label, key="sidebar_theme_toggle", help=_toggle_help):
                st.session_state.ek_theme = "light" if _DARK else "dark"
                st.rerun()

        # ── Nav radio con etiquetas limpias ───────────────────────────────────
        page = st.radio(
            "nav",
            options=[n[0] for n in _NAV],
            label_visibility="collapsed",
            key="main_nav",
        )

        st.divider()

        # ── Vault stats ────────────────────────────────────────────────────────
        from core.storage import load_credentials
        try:
            df = load_credentials(st.session_state.master_password)
            total = len(df)
            active = (df["active"].astype(str).str.lower() != "false").sum()
            # SVG lock pequeño + texto
            st.markdown(
                f'<div class="ek-vault-summary">'
                f'<svg width="11" height="11" viewBox="0 0 24 24" fill="none" '
                f'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                f'stroke-linejoin="round" style="vertical-align:middle;margin-right:4px;opacity:0.6">'
                f'<path d="{_SVG_LOCK}"/></svg>'
                f'{total} credenciales &nbsp;·&nbsp; {int(active)} activas'
                f'</div>',
                unsafe_allow_html=True,
            )
        except Exception:
            pass

        # SVG logout icon
        _svg_logout = "M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"
        if st.button("Cerrar sesión", use_container_width=True, key="btn_logout"):
            st.session_state.master_password = None
            st.session_state.authenticated = False
            st.session_state.security_alert_done = False
            st.session_state.pop("ai_messages", None)
            st.rerun()

        # ── UX law badge ───────────────────────────────────────────────────────
        selected_nav = next((n for n in _NAV if n[0] == page), _NAV[0])
        st.markdown(f"""
        <div class="ek-ux-badge">
            Ley UX activa:<br>
            <strong>{selected_nav[2]}</strong>
        </div>
        """, unsafe_allow_html=True)

    # ── Enrutamiento ───────────────────────────────────────────────────────────
    mp = st.session_state.master_password

    # Primera pantalla tras iniciar sesión: alerta flotante si hay claves inseguras
    _maybe_show_security_alert(mp)

    if page == "Panel principal":
        from views import dashboard
        dashboard.render(mp)

    elif page == "Transformador":
        from views import transformer
        transformer.render()

    elif page == "Permisos":
        from views import permissions
        permissions.render(mp)

    elif page == "Ghost Access":
        from views import ghost_access
        ghost_access.render(mp)

    elif page == "Vidas Salvadas":
        from views import stats
        stats.render(mp)

    elif page == "Asistente IA":
        from views import ai_assistant
        ai_assistant.render(mp)


# ─── Entry point ───────────────────────────────────────────────────────────────
if not st.session_state.authenticated:
    show_lock_screen()
else:
    show_app()
