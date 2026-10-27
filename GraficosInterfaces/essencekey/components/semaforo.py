"""
components/semaforo.py
Componente visual del Semáforo de Salud de la Clave.

Ley de Von Restorff (Aislamiento):
  El indicador de color 🔴🟡🟢 destaca visualmente sobre el texto plano,
  guiando la atención al estado de seguridad sin necesidad de leer.
"""

import streamlit.components.v1 as components
from core.health_checker import evaluate, HealthResult


# ─── Paleta por nivel — Things/Destiny design system ──────────────────────────
_PALETTE = {
    "insecure": {
        "bg":     "rgba(239,68,68,0.10)",
        "border": "rgba(239,68,68,0.35)",
        "badge":  "#ef4444",
        "text":   "#fca5a5",
        "bar":    "#ef4444",
    },
    "acceptable": {
        "bg":     "rgba(245,158,11,0.10)",
        "border": "rgba(245,158,11,0.35)",
        "badge":  "#f59e0b",
        "text":   "#fcd34d",
        "bar":    "#f59e0b",
    },
    "strong": {
        "bg":     "rgba(52,211,153,0.08)",
        "border": "rgba(52,211,153,0.28)",
        "badge":  "#34d399",
        "text":   "#6ee7b7",
        "bar":    "#34d399",
    },
}


def _build_html(result: HealthResult) -> str:
    """Genera el HTML completo del componente semáforo."""
    p = _PALETTE[result.level]
    bar_width = result.score

    tips_html = ""
    if result.tips:
        items = "".join(f"<li style='margin-bottom:4px'>{tip}</li>" for tip in result.tips)
        tips_html = (
            f"<ul style='margin:8px 0 0 0;padding-left:18px;"
            f"color:{p['text']};font-size:13px;opacity:0.85'>{items}</ul>"
        )

    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: transparent;
    font-family: ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
    padding: 4px;
  }}
  .card {{
    background: {p['bg']};
    border: 1px solid {p['border']};
    border-radius: 18px;
    padding: 14px 16px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.15), 0 0 2px rgba(0,0,0,0.08);
  }}
  .top-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 10px;
  }}
  .left {{ display: flex; align-items: center; gap: 8px; }}
  .dot {{
    width: 10px; height: 10px; border-radius: 50%;
    background: {p['badge']}; flex-shrink: 0;
  }}
  .badge {{
    background: {p['badge']};
    color: #fff;
    font-size: 11px;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 999px;
    letter-spacing: 0.4px;
    text-transform: uppercase;
  }}
  .score {{
    font-size: 17px;
    font-weight: 700;
    color: {p['badge']};
  }}
  .bar-bg {{
    background: rgba(128,128,128,0.12);
    border-radius: 999px;
    height: 5px;
    margin-bottom: 10px;
    overflow: hidden;
  }}
  .bar-fill {{
    width: {bar_width}%;
    height: 100%;
    background: {p['bar']};
    border-radius: 999px;
  }}
  .message {{
    font-size: 13px;
    color: {p['text']};
    font-style: italic;
    line-height: 1.5;
  }}
</style>
</head>
<body>
  <div class="card">
    <div class="top-row">
      <div class="left">
        <span class="dot"></span>
        <span class="badge">{result.label}</span>
      </div>
      <span class="score">{result.score}/100</span>
    </div>
    <div class="bar-bg"><div class="bar-fill"></div></div>
    <div class="message">"{result.message}"</div>
    {tips_html}
  </div>
</body>
</html>"""


def render_semaforo(password: str, key: str = "semaforo") -> HealthResult:
    """
    Renderiza el componente Semáforo en Streamlit usando st.components.v1.html
    para garantizar que el HTML se renderice correctamente.
    Devuelve el HealthResult para que el caller pueda usarlo.
    """
    result = evaluate(password)
    # Calcular altura dinámica según cantidad de tips
    height = 120 + len(result.tips) * 22
    components.html(_build_html(result), height=height, scrolling=False)
    return result


def render_semaforo_inline(password: str) -> HealthResult:
    """
    Versión compacta: badge de color + score en una línea.
    Útil para tarjetas de credenciales en el dashboard.
    """
    result = evaluate(password)
    p = _PALETTE[result.level]
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    background:transparent;
    font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
  }}
  .badge {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: {p['bg']};
    border: 1px solid {p['border']};
    border-radius: 999px;
    padding: 3px 10px;
    font-size: 12px;
    font-weight: 600;
    color: {p['text']};
  }}
  .dot {{
    width: 8px; height: 8px; border-radius: 50%;
    background: {p['badge']}; flex-shrink: 0;
  }}
</style>
</head>
<body>
  <span class="badge"><span class="dot"></span>{result.label} &middot; {result.score}/100</span>
</body>
</html>"""
    components.html(html, height=36, scrolling=False)
    return result
