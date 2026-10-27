"""
core/storage.py
CRUD del almacén de credenciales.
Internamente el almacén es un DataFrame de pandas serializado como CSV.
El CSV nunca toca el disco en texto plano; siempre se cifra con core/crypto.
"""

import io
import os
from datetime import datetime
import pandas as pd

from core.crypto import encrypt_to_file, decrypt_from_file, file_exists

# Ruta por defecto del almacén cifrado (dentro de la carpeta del proyecto)
_DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "vault.enc")
_DEFAULT_PATH = os.path.normpath(_DEFAULT_PATH)

# Columnas del DataFrame
COLUMNS = [
    "id",           # UUID string
    "site",         # URL o nombre del sitio
    "username",     # Usuario / email
    "password",     # Contraseña (en claro dentro del vault cifrado)
    "category",     # Categoría libre (Trabajo, Personal, etc.)
    "strength",     # Puntuación 0-100 calculada por health_checker
    "created_at",   # ISO datetime string
    "last_used",    # ISO datetime string
    "active",       # bool: True = activo, False = revocado
]


# ─── helpers internos ────────────────────────────────────────────────────────

def _empty_df() -> pd.DataFrame:
    return pd.DataFrame(columns=COLUMNS)


def _load_raw(password: str, path: str) -> pd.DataFrame:
    """Descifra el vault y devuelve un DataFrame. Si no existe, retorna vacío."""
    if not file_exists(path):
        return _empty_df()
    csv_text = decrypt_from_file(password, path)
    if not csv_text.strip():
        return _empty_df()
    df = pd.read_csv(io.StringIO(csv_text), dtype=str)
    # Asegurar que todas las columnas existen aunque el archivo sea antiguo
    for col in COLUMNS:
        if col not in df.columns:
            df[col] = ""
    df["active"] = df["active"].map(lambda v: str(v).lower() != "false")
    return df[COLUMNS]


def _save_raw(df: pd.DataFrame, password: str, path: str) -> None:
    """Serializa el DataFrame a CSV y lo cifra en disco."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    csv_text = df[COLUMNS].to_csv(index=False)
    encrypt_to_file(csv_text, password, path)


# ─── API pública ──────────────────────────────────────────────────────────────

def load_credentials(password: str, path: str = _DEFAULT_PATH) -> pd.DataFrame:
    """Carga y devuelve todas las credenciales del vault."""
    return _load_raw(password, path)


def save_credentials(df: pd.DataFrame, password: str, path: str = _DEFAULT_PATH) -> None:
    """Persiste el DataFrame completo al vault cifrado."""
    _save_raw(df, password, path)


def add_credential(
    site: str,
    username: str,
    password_entry: str,
    password: str,
    category: str = "General",
    strength: int = 0,
    path: str = _DEFAULT_PATH,
) -> pd.DataFrame:
    """Añade una nueva credencial. Devuelve el DataFrame actualizado."""
    import uuid
    df = _load_raw(password, path)
    now = datetime.now().isoformat(timespec="seconds")
    new_row = {
        "id": str(uuid.uuid4()),
        "site": site,
        "username": username,
        "password": password_entry,
        "category": category,
        "strength": str(strength),
        "created_at": now,
        "last_used": now,
        "active": True,
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    _save_raw(df, password, path)
    return df


def update_credential(
    cred_id: str,
    updates: dict,
    password: str,
    path: str = _DEFAULT_PATH,
) -> pd.DataFrame:
    """Actualiza campos de una credencial por su id. Devuelve el DataFrame actualizado."""
    df = _load_raw(password, path)
    mask = df["id"] == cred_id
    if not mask.any():
        raise KeyError(f"Credencial '{cred_id}' no encontrada.")
    for key, val in updates.items():
        if key in COLUMNS:
            df.loc[mask, key] = val
    _save_raw(df, password, path)
    return df


def delete_credential(
    cred_id: str,
    password: str,
    path: str = _DEFAULT_PATH,
) -> pd.DataFrame:
    """Elimina una credencial por su id. Devuelve el DataFrame actualizado."""
    df = _load_raw(password, path)
    df = df[df["id"] != cred_id].reset_index(drop=True)
    _save_raw(df, password, path)
    return df


def revoke_credential(
    cred_id: str,
    password: str,
    path: str = _DEFAULT_PATH,
) -> pd.DataFrame:
    """Revoca el acceso de una credencial (active = False) sin eliminarla."""
    return update_credential(cred_id, {"active": False}, password, path)


def vault_exists(path: str = _DEFAULT_PATH) -> bool:
    """Comprueba si ya existe un vault en disco."""
    return file_exists(path)
