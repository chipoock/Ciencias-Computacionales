"""
views/stats.py
Historial de Vidas Salvadas — Sprint 5

Gamificación y motivación basada en métricas de ciberseguridad.

Leyes UX aplicadas:
  - Ley de Miller: grupos de métricas agrupadas en chunks de ≤7.
  - Ley de Jakob: gráficas y contadores familiares (como dashboards de fitness).
  - Control Total (objetivo UX del doc): el usuario ve exactamente qué sitios
    están vinculados y qué tan sana está su higiene de contraseñas.
"""

import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from datetime import datetime, timedelta
from core.storage import load_credentials, COLUMNS
from core.health_checker import evaluate


def _reload(master_password: str) -> pd.DataFrame:
    try:
        return load_credentials(master_password)
    except ValueError:
        st.error("Error al descifrar el vault.")
        return pd.DataFrame(columns=COLUMNS)


def _days_since(date_str: str) -> int:
    try:
        dt = datetime.fromisoformat(str(date_str))
        return (datetime.now() - dt).days
    except Exception:
        return 0


def _level_counts(df: pd.DataFrame) -> dict:
    counts = {"strong": 0, "acceptable": 0, "insecure": 0}
    for pwd in df["password"]:
        if pwd:
            counts[evaluate(str(pwd)).level] += 1
    return counts


def _score_gauge_html(score: int, label: str, color: str, dark: bool) -> str:
    """Gauge circular SVG — design system Things/Destiny."""
    radius = 40
    circumference = 2 * 3.14159 * radius
    dash = circumference * score / 100
    gap  = circumference - dash
    label_color = "#9ba1a6" if dark else "#838b96"
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{
    background:transparent;
    font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
    display:flex;justify-content:center;align-items:center;height:100%;padding:4px
  }}
  .wrap{{text-align:center}}
  .val{{font-size:20px;font-weight:800;fill:{color}}}
</style>
</head><body>
<div class="wrap">
  <svg width="96" height="96" viewBox="0 0 100 100">
    <circle cx="50" cy="50" r="{radius}" fill="none"
            stroke="rgba(128,128,128,0.15)" stroke-width="7"/>
    <circle cx="50" cy="50" r="{radius}" fill="none"
            stroke="{color}" stroke-width="7"
            stroke-dasharray="{dash:.1f} {gap:.1f}"
            stroke-linecap="round"
            transform="rotate(-90 50 50)"/>
    <text x="50" y="54" text-anchor="middle" class="val">{score}</text>
  </svg>
  <div style="font-size:11px;color:{label_color};margin-top:2px;letter-spacing:0.3px">{label}</div>
</div>
</body></html>"""


def _trophy_html(title: str, value: str, desc: str, color: str, dark: bool) -> str:
    if dark:
        card_bg  = "#1c1f24"
        ink_col  = "#f0f2f5"
        fog_col  = "#9ba1a6"
    else:
        card_bg  = "#ffffff"
        ink_col  = "#303336"
        fog_col  = "#838b96"

    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{
    background:transparent;
    font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
    padding:2px
  }}
  .card{{
    background:{card_bg};
    border:1px solid {color}55;
    border-radius:18px;
    padding:16px 14px;
    text-align:center;
    box-shadow:0 2px 8px rgba(0,0,0,0.18),0 0 2px rgba(0,0,0,0.1);
  }}
  .dot{{
    width:28px;height:28px;border-radius:50%;
    background:{color}22;border:2px solid {color}55;
    display:inline-flex;align-items:center;justify-content:center;
    margin-bottom:6px;
  }}
  .dot-inner{{
    width:10px;height:10px;border-radius:50%;background:{color};
  }}
  .val{{font-size:26px;font-weight:800;color:{color};margin-bottom:4px;line-height:1.2}}
  .title{{font-size:13px;font-weight:600;color:{ink_col};margin-bottom:4px}}
  .desc{{font-size:11px;color:{fog_col};line-height:1.4}}
</style>
</head><body>
<div class="card">
  <div class="dot"><div class="dot-inner"></div></div>
  <div class="val">{value}</div>
  <div class="title">{title}</div>
  <div class="desc">{desc}</div>
</div>
</body></html>"""


def _bar_chart_html(data: dict, title: str, dark: bool) -> str:
    """Barra horizontal HTML — design system Things/Destiny."""
    if not data:
        return ""
    max_val = max(data.values()) or 1
    bars = ""
    colors = ["#4f91fb", "#a78bfa", "#34d399", "#f59e0b", "#ef4444", "#fb923c", "#818cf8"]
    label_color = "#9ba1a6" if dark else "#838b96"
    title_color = "#f0f2f5" if dark else "#303336"
    for i, (label, val) in enumerate(sorted(data.items(), key=lambda x: -x[1])):
        width = int(val / max_val * 100)
        col = colors[i % len(colors)]
        bars += f"""
        <div style="margin-bottom:10px">
          <div style="display:flex;justify-content:space-between;
                      font-size:12px;color:{label_color};margin-bottom:4px">
            <span>{label}</span>
            <span style="color:{col};font-weight:700">{val}</span>
          </div>
          <div style="background:rgba(128,128,128,0.12);border-radius:999px;
                      height:6px;overflow:hidden">
            <div style="width:{width}%;height:100%;background:{col};
                        border-radius:999px"></div>
          </div>
        </div>"""

    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{
    background:transparent;
    font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
    padding:4px
  }}
  h4{{font-size:13px;color:{title_color};margin-bottom:12px;font-weight:600;letter-spacing:0.3px}}
</style>
</head><body>
<h4>{title}</h4>
{bars}
</body></html>"""


def _render_poor_table(rows: list, dark: bool) -> None:
    """Tabla HTML propia para 'Claves que necesitan atención' — tematizable."""
    import html as _html

    surface  = "#1c1f24" if dark else "#ffffff"
    surface2 = "#23272e" if dark else "#f8fafc"
    border   = "#2d323b" if dark else "#dfe3e8"
    ink      = "#f0f2f5" if dark else "#303336"
    fog      = "#9ba1a6" if dark else "#838b96"
    bar_track= "#333842" if dark else "rgba(0,0,0,0.08)"

    LEVEL_COL = {
        "insecure":   "#ef4444" if dark else "#dc2626",
        "acceptable": "#f59e0b" if dark else "#d97706",
        "strong":     "#34d399" if dark else "#059669",
    }

    rows_html = ""
    for i, r in enumerate(rows):
        bg = surface if i % 2 == 0 else surface2
        col = LEVEL_COL.get(r["level"], fog)
        score_pct = r["score"]
        site  = _html.escape(r["site"])
        user  = _html.escape(r["user"])
        cat   = _html.escape(r["categoria"])
        label = _html.escape(r["estado"])
        rows_html += f"""
        <tr style="background:{bg}">
          <td style="padding:10px 14px;font-size:13px;font-weight:600;color:{ink};
                     border-bottom:1px solid {border}">{site}</td>
          <td style="padding:10px 14px;font-size:12px;color:{fog};
                     border-bottom:1px solid {border}">{user}</td>
          <td style="padding:10px 14px;border-bottom:1px solid {border};min-width:100px">
            <div style="background:{bar_track};border-radius:999px;height:6px;overflow:hidden">
              <div style="width:{score_pct}%;height:100%;background:{col};border-radius:999px"></div>
            </div>
            <div style="font-size:11px;color:{col};font-weight:700;margin-top:3px">{score_pct}/100</div>
          </td>
          <td style="padding:10px 14px;border-bottom:1px solid {border}">
            <span style="background:{col}22;border:1px solid {col}55;color:{col};
                         font-size:11px;font-weight:600;padding:2px 9px;
                         border-radius:999px;text-transform:uppercase;
                         letter-spacing:0.4px;white-space:nowrap">{label}</span>
          </td>
          <td style="padding:10px 14px;font-size:12px;color:{fog};
                     border-bottom:1px solid {border}">{cat}</td>
        </tr>"""

    html = f"""
    <div style="background:{surface};border:1px solid {border};border-radius:18px;
                overflow:hidden;box-shadow:0 2px 8px rgba(0,0,0,{'0.18' if dark else '0.06'})">
      <table style="width:100%;border-collapse:collapse;table-layout:fixed">
        <colgroup>
          <col style="width:22%"><col style="width:24%"><col style="width:20%">
          <col style="width:18%"><col style="width:16%">
        </colgroup>
        <thead>
          <tr style="background:{surface2}">
            <th style="padding:10px 14px;font-size:11px;font-weight:600;color:{fog};
                       text-transform:uppercase;letter-spacing:0.5px;
                       text-align:left;border-bottom:1px solid {border}">Sitio</th>
            <th style="padding:10px 14px;font-size:11px;font-weight:600;color:{fog};
                       text-transform:uppercase;letter-spacing:0.5px;
                       text-align:left;border-bottom:1px solid {border}">Usuario</th>
            <th style="padding:10px 14px;font-size:11px;font-weight:600;color:{fog};
                       text-transform:uppercase;letter-spacing:0.5px;
                       text-align:left;border-bottom:1px solid {border}">Score</th>
            <th style="padding:10px 14px;font-size:11px;font-weight:600;color:{fog};
                       text-transform:uppercase;letter-spacing:0.5px;
                       text-align:left;border-bottom:1px solid {border}">Estado</th>
            <th style="padding:10px 14px;font-size:11px;font-weight:600;color:{fog};
                       text-transform:uppercase;letter-spacing:0.5px;
                       text-align:left;border-bottom:1px solid {border}">Categoría</th>
          </tr>
        </thead>
        <tbody>{rows_html}</tbody>
      </table>
    </div>"""

    st.markdown(html, unsafe_allow_html=True)


def render(master_password: str):
    dark = st.session_state.get("ek_theme", "dark") == "dark"

    st.title("Vidas Salvadas")
    st.caption(
        "Tu historial de ciberseguridad. Cada clave mejorada y cuenta limpiada "
        "es una victoria contra el robo de credenciales."
    )

    df = _reload(master_password)

    if len(df) == 0:
        st.info("Agrega credenciales en el Panel principal para ver tus estadísticas.")
        return

    # ── Cálculo de métricas ────────────────────────────────────────────────────
    total        = len(df)
    levels       = _level_counts(df)
    active_count = (df["active"].astype(str).str.lower() != "false").sum()
    revoked_count = total - active_count

    # Cuentas inactivas (>180 días)
    df["_days"] = df["last_used"].apply(_days_since)
    ghosts = (df["_days"] >= 180).sum()

    # Contraseñas "únicas" vs repetidas (mismo hash de longitud+chars como proxy)
    pwd_vals = df["password"].dropna().astype(str).tolist()
    repeated = total - len(set(pwd_vals))

    # Score global promedio
    scores = [evaluate(str(p)).score for p in pwd_vals if p]
    avg_score = int(sum(scores) / len(scores)) if scores else 0

    # Distribución por categoría
    cat_dist = df["category"].value_counts().to_dict() if len(df) > 0 else {}

    # "Vidas salvadas": claves fuertes + cuentas revocadas (limpieza)
    vidas = levels["strong"] + int(revoked_count)

    # ── Trofeos principales — gamificación ────────────────────────────────────
    st.subheader("Tus logros")

    t1, t2, t3, t4 = st.columns(4)
    trophy_data = [
        (t1, "Vidas Salvadas",       str(vidas),             "Claves fuertes + cuentas limpiadas",   "#4f91fb"),
        (t2, "Claves Blindadas",     str(levels["strong"]),  "Contraseñas con score 70-100",          "#34d399"),
        (t3, "Cuentas Limpiadas",    str(int(revoked_count)),"Accesos revocados o eliminados",        "#a78bfa"),
        (t4, "Fantasmas Detectados", str(int(ghosts)),       "Cuentas inactivas +6 meses",            "#f59e0b"),
    ]
    for col, title, val, desc, color in trophy_data:
        with col:
            components.html(_trophy_html(title, val, desc, color, dark),
                            height=150, scrolling=False)

    st.divider()

    # ── Score global + distribución ───────────────────────────────────────────
    st.subheader("Estado de tu vault")

    col_gauges, col_chart = st.columns([1, 1.5], gap="large")

    with col_gauges:
        st.caption("Puntuación promedio de tus contraseñas")
        g1, g2, g3 = st.columns(3)
        gauge_data = [
            (g1, avg_score,              "Score Global",  "#4f91fb" if avg_score >= 70 else "#f59e0b" if avg_score >= 40 else "#ef4444"),
            (g2, int(levels["strong"] / total * 100) if total else 0,  "% Seguras",  "#34d399"),
            (g3, int(active_count / total * 100) if total else 0,      "% Activas",  "#a78bfa"),
        ]
        for col, score, label, color in gauge_data:
            with col:
                components.html(_score_gauge_html(score, label, color, dark),
                                height=120, scrolling=False)

    with col_chart:
        if cat_dist:
            components.html(
                _bar_chart_html(cat_dist, "Credenciales por categoría", dark),
                height=max(120, len(cat_dist) * 38 + 40),
                scrolling=False
            )

    st.divider()

    # ── Desglose de salud — Ley de Miller: 3 grupos ───────────────────────────
    st.subheader("Desglose por nivel de seguridad")

    mc1, mc2, mc3 = st.columns(3)
    mc1.metric("Claves Robustas",    levels["strong"],
               help="Score 70-100 — blindadas y cifradas")
    mc2.metric("Aceptables",       levels["acceptable"],
               help="Score 40-69 — les falta un símbolo")
    mc3.metric("Inseguras",        levels["insecure"],
               delta=f"-{levels['insecure']}" if levels["insecure"] else None,
               delta_color="inverse",
               help="Score 0-39 — vulnerables, mejóralas")

    st.divider()

    # ── Tabla de ranking de claves (top 7 peores primero) — Ley de Miller ─────
    st.subheader("Claves que necesitan atención")
    st.caption("Las 7 más vulnerables de tu vault, ordenadas por urgencia.")

    poor = []
    for _, row in df.iterrows():
        pwd = str(row.get("password", ""))
        if not pwd:
            continue
        h = evaluate(pwd)
        if h.level in ("insecure", "acceptable"):
            poor.append({
                "site":     str(row.get("site", "—")),
                "user":     str(row.get("username", "—")),
                "score":    h.score,
                "estado":   h.label,
                "categoria":str(row.get("category", "—")),
                "level":    h.level,
            })

    if poor:
        poor_sorted = sorted(poor, key=lambda x: x["score"])[:7]
        _render_poor_table(poor_sorted, dark)
        st.caption(
            "Ve al **Transformador** para fortalecer estas claves sin perder su esencia."
        )
    else:
        st.success("Todas tus contraseñas están en niveles aceptables o superiores.")

    st.divider()

    # ── Mensaje motivacional final ─────────────────────────────────────────────
    if avg_score >= 70:
        st.success("**Vault élite.** Tu higiene de contraseñas es excelente. Sigue así.")
    elif avg_score >= 40:
        st.warning("**Vas bien.** Mejora las claves en rojo y alcanzarás el nivel élite.")
    else:
        st.error("**Tu vault necesita atención.** Usa el Transformador para blindar tus claves.")