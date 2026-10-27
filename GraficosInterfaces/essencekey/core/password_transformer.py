"""
core/password_transformer.py
Transforma una contraseña aplicando uno de los 3 estilos disponibles.

Ley de Hick: exactamente 3 opciones → menos tiempo de decisión.

Estilos:
  1. hacker_suave  — intercala símbolos y números preservando legibilidad
  2. fonetico      — Leet Speak inteligente (vocales → símbolos similares)
  3. directo       — añade un bloque de fortaleza al inicio y al final
"""

import random
import re
import string


# ─── Mapas de sustitución ──────────────────────────────────────────────────────

# Leet Speak: cada vocal/letra tiene múltiples alternativas para variedad
_LEET_MAP: dict[str, list[str]] = {
    "a": ["4", "@", "^"],
    "e": ["3", "€", "&"],
    "i": ["1", "!", "|"],
    "o": ["0", "()", "°"],
    "s": ["$", "5", "§"],
    "t": ["7", "+"],
    "l": ["1", "|"],
    "g": ["9", "&"],
    "b": ["8", "ß"],
}

# Símbolos para inserción en hacker_suave
_SYMBOLS = "!@#$%^&*-_=+"


# ─── Estilos ───────────────────────────────────────────────────────────────────

def hacker_suave(password: str) -> str:
    """
    Inserta símbolos y números en posiciones estratégicas.
    Añade mayúsculas y un símbolo al final.
    Preserva legibilidad: la palabra base sigue siendo reconocible.
    """
    if not password:
        return password

    # Capitalizar primera letra de cada "palabra" separada por espacios/guiones
    base = re.sub(r"(\b\w)", lambda m: m.group().upper(), password)

    # Insertar un símbolo aleatorio después del 40% de los caracteres
    result = []
    rng = random.Random(sum(ord(c) for c in password))  # determinista por clave
    for i, ch in enumerate(base):
        result.append(ch)
        if i > 0 and i % 3 == 0:
            result.append(rng.choice(_SYMBOLS))

    # Añadir dígito + símbolo al final para garantizar variedad
    result.append(str(rng.randint(1, 9)))
    result.append(rng.choice(_SYMBOLS))

    return "".join(result)


def fonetico(password: str) -> str:
    """
    Leet Speak Inteligente: sustituye vocales y letras clave por símbolos
    fonéticamente similares. La mente sigue leyendo la palabra en voz alta.
    """
    if not password:
        return password

    rng = random.Random(sum(ord(c) for c in password))
    result = []

    for ch in password:
        lower = ch.lower()
        if lower in _LEET_MAP:
            # Sustituir ~60% de las ocurrencias para no romper legibilidad total
            if rng.random() < 0.65:
                replacement = rng.choice(_LEET_MAP[lower])
                # Respetar mayúsculas originales donde aplique
                result.append(replacement)
                continue
        result.append(ch)

    transformed = "".join(result)

    # Garantizar al menos una mayúscula si no tiene
    if not any(c.isupper() for c in transformed):
        # Capitalizar el primer carácter alfa
        for i, c in enumerate(list(transformed)):
            if c.isalpha():
                lst = list(transformed)
                lst[i] = c.upper()
                transformed = "".join(lst)
                break

    return transformed


def directo(password: str) -> str:
    """
    Añade un prefijo de fortaleza y un sufijo de entropía.
    La estructura mental es: [BLOQUE]password[SUFIJO].
    Mínima modificación a la contraseña original.
    """
    if not password:
        return password

    rng = random.Random(sum(ord(c) for c in password))

    # Prefijo: 1 mayúscula + 1 símbolo
    prefix_upper = rng.choice(string.ascii_uppercase)
    prefix_sym = rng.choice("!@#$")

    # Sufijo: 2 dígitos + 1 símbolo
    suffix_digits = str(rng.randint(10, 99))
    suffix_sym = rng.choice("%^&*")

    return f"{prefix_upper}{prefix_sym}{password}{suffix_digits}{suffix_sym}"


# ─── API pública ───────────────────────────────────────────────────────────────

STYLES: dict[str, dict] = {
    "hacker_suave": {
        "label": "Hacker Suave",
        "description": (
            "Agrega símbolos y números intercalados manteniendo "
            "la palabra base tal cual. Legible y robusto."
        ),
        "fn": hacker_suave,
    },
    "fonetico": {
        "label": "Fonético (Leet Speak)",
        "description": (
            "Sustituye vocales por símbolos similares ($3 por S3, "
            "$A$ por SA$). Tu mente la sigue leyendo en voz alta."
        ),
        "fn": fonetico,
    },
    "directo": {
        "label": "Directo",
        "description": (
            "Envuelve tu clave original con un prefijo y sufijo de "
            "entropía. Mínimo cambio, máximo impacto en seguridad."
        ),
        "fn": directo,
    },
}


def transform(password: str, style: str) -> str:
    """
    Aplica el estilo indicado a la contraseña.
    style debe ser una de las claves de STYLES.
    """
    if style not in STYLES:
        raise ValueError(f"Estilo '{style}' no existe. Opciones: {list(STYLES.keys())}")
    return STYLES[style]["fn"](password)
