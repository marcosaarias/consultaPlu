import sqlite3

from pathlib import Path
from urllib.parse import quote
from app.config import Config


def obtener_ruta_db(sucursal):

    sucursal = sucursal.upper().strip()

    if sucursal not in Config.SUCURSALES:
        raise ValueError("Sucursal no válida")

    ruta_red = Config.SUCURSALES[sucursal]["ruta_red"]

    ruta_db = Path(ruta_red) / Config.SQLITE_PATH

    if not ruta_db.is_file():
        raise FileNotFoundError(
            f"Base de datos no disponible para {sucursal}"
        )

    return ruta_db


def conectar_db(sucursal):

    ruta_db = obtener_ruta_db(sucursal)

    # Convertir ruta UNC a una URI compatible
    ruta_normalizada = ruta_db.as_posix()

    uri = "file://" + quote(
        ruta_normalizada, safe="/:"
    ) + "?mode=ro"

    conexion = sqlite3.connect(
        uri,
        uri=True,
        timeout=Config.CONNECTION_TIMEOUT
    )

    conexion.row_factory = sqlite3.Row

    conexion.execute("PRAGMA query_only = ON")

    return conexion