"""
core/health_checker.py
Evalúa la fortaleza de una contraseña y devuelve un resultado
estructurado que el componente Semáforo usa para renderizar.

Escala de puntuación (0-100):
  0–39   → INSEGURA  🔴
  40–69  → ACEPTABLE 🟡
  70–100 → CHIDA     🟢
"""

import re
from dataclasses import dataclass
from typing import Literal


Level = Literal["insecure", "acceptable", "strong"]


@dataclass
class HealthResult:
    score: int           # 0-100
    level: Level
    emoji: str
    label: str
    message: str
    tips: list[str]


# ─── Pesos de cada criterio ────────────────────────────────────────────────────
_CRITERIA = {
    "length_8":       10,   # al menos 8 caracteres
    "length_12":      10,   # al menos 12 caracteres
    "length_16":      10,   # al menos 16 caracteres
    "uppercase":      10,   # tiene mayúsculas
    "lowercase":      10,   # tiene minúsculas
    "digits":         10,   # tiene dígitos
    "symbols":        15,   # tiene símbolos especiales
    "no_repeat":      10,   # no repite el mismo carácter 3+ veces seguidas
    "no_common":      15,   # no es una contraseña común conocida
}

_COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123",
    "password1", "111111", "iloveyou", "admin", "letmein",
    "welcome", "monkey", "dragon", "master", "sunshine",
    "shadow", "123123", "football", "passw0rd", "superman",
}


def _score(password: str) -> tuple[int, list[str]]:
    """Calcula el score y la lista de tips de mejora."""
    p = password
    score = 0
    tips: list[str] = []

    # Longitud
    if len(p) >= 8:
        score += _CRITERIA["length_8"]
    else:
        tips.append("Usa al menos 8 caracteres.")

    if len(p) >= 12:
        score += _CRITERIA["length_12"]
    else:
        tips.append("Aumenta a 12+ caracteres para mayor seguridad.")

    if len(p) >= 16:
        score += _CRITERIA["length_16"]

    # Variedad de caracteres
    if re.search(r"[A-Z]", p):
        score += _CRITERIA["uppercase"]
    else:
        tips.append("Añade al menos una letra MAYÚSCULA.")

    if re.search(r"[a-z]", p):
        score += _CRITERIA["lowercase"]
    else:
        tips.append("Añade al menos una letra minúscula.")

    if re.search(r"\d", p):
        score += _CRITERIA["digits"]
    else:
        tips.append("Incluye al menos un número.")

    if re.search(r"[^A-Za-z0-9]", p):
        score += _CRITERIA["symbols"]
    else:
        tips.append("Agrega un símbolo especial (!@#$%^&*).")

    # No repetición de caracteres consecutivos
    if not re.search(r"(.)\1{2,}", p):
        score += _CRITERIA["no_repeat"]
    else:
        tips.append("Evita repetir el mismo carácter 3 veces seguidas.")

    # No es contraseña común
    if p.lower() not in _COMMON_PASSWORDS:
        score += _CRITERIA["no_common"]
    else:
        tips.append("Esta contraseña es extremadamente común. ¡Cámbiala!")

    return min(score, 100), tips


def evaluate(password: str) -> HealthResult:
    """
    Evalúa la contraseña y retorna un HealthResult completo.
    Es la función principal que usan los componentes UI.
    """
    if not password:
        return HealthResult(
            score=0, level="insecure", emoji="🔴",
            label="Sin contraseña",
            message="Introduce una contraseña para evaluarla.",
            tips=[],
        )

    score, tips = _score(password)

    if score < 40:
        return HealthResult(
            score=score, level="insecure", emoji="🔴",
            label="Insegura / Repetida",
            message="Esta clave es vulnerable. ¿Quieres blindarla?",
            tips=tips,
        )
    elif score < 70:
        return HealthResult(
            score=score, level="acceptable", emoji="🟡",
            label="Aceptable",
            message="Buena base, pero le falta un símbolo para ser impenetrable.",
            tips=tips,
        )
    else:
        return HealthResult(
            score=score, level="strong", emoji="🟢",
            label="Contraseña Robusta",
            message="¡Excelente! Tu clave está blindada y encriptada.",
            tips=[],
        )
