"""
core/crypto.py
Cifrado y descifrado AES-256-GCM del archivo CSV de credenciales.
La clave maestra se deriva de la contraseña del usuario con PBKDF2.
"""

import os
import base64
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# Constantes
_SALT_SIZE = 16      # bytes
_NONCE_SIZE = 12     # bytes (estándar GCM)
_ITERATIONS = 260_000


def _derive_key(password: str, salt: bytes) -> bytes:
    """Deriva una clave AES-256 a partir de la contraseña maestra y un salt."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=_ITERATIONS,
    )
    return kdf.derive(password.encode("utf-8"))


def encrypt(plaintext: str, password: str) -> bytes:
    """
    Cifra un string con AES-256-GCM.
    Devuelve: salt(16) + nonce(12) + ciphertext_con_tag
    """
    salt = os.urandom(_SALT_SIZE)
    nonce = os.urandom(_NONCE_SIZE)
    key = _derive_key(password, salt)
    aesgcm = AESGCM(key)
    ct = aesgcm.encrypt(nonce, plaintext.encode("utf-8"), None)
    return salt + nonce + ct


def decrypt(blob: bytes, password: str) -> str:
    """
    Descifra un blob producido por encrypt().
    Lanza ValueError si la contraseña es incorrecta o el blob está corrupto.
    """
    if len(blob) < _SALT_SIZE + _NONCE_SIZE + 16:
        raise ValueError("Archivo de credenciales dañado o vacío.")
    salt = blob[:_SALT_SIZE]
    nonce = blob[_SALT_SIZE:_SALT_SIZE + _NONCE_SIZE]
    ct = blob[_SALT_SIZE + _NONCE_SIZE:]
    key = _derive_key(password, salt)
    aesgcm = AESGCM(key)
    try:
        plain = aesgcm.decrypt(nonce, ct, None)
    except Exception:
        raise ValueError("Contraseña maestra incorrecta o archivo corrupto.")
    return plain.decode("utf-8")


def encrypt_to_file(plaintext: str, password: str, path: str) -> None:
    """Cifra plaintext y escribe el blob binario en path."""
    blob = encrypt(plaintext, password)
    with open(path, "wb") as f:
        f.write(blob)


def decrypt_from_file(password: str, path: str) -> str:
    """Lee el blob binario de path y lo descifra."""
    with open(path, "rb") as f:
        blob = f.read()
    return decrypt(blob, password)


def file_exists(path: str) -> bool:
    """Comprueba si el archivo de almacenamiento existe."""
    return os.path.isfile(path)
