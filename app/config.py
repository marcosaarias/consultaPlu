import os
import json

from pathlib import Path, PureWindowsPath
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


def cargar_sucursales():
    ruta = BASE_DIR / "config" / "sucursales.json"

    with open(ruta, encoding="utf-8") as archivo:
        sucursales = json.load(archivo)

    for codigo, datos in sucursales.items():

        ruta_red = os.getenv(
            datos["ip_env"], ""
        ).strip()

        if not ruta_red:
            raise ValueError(
                f"Falta configurar la ruta de {codigo}"
            )

        if not (
            ruta_red.startswith("\\\\")
            and PureWindowsPath(ruta_red).is_absolute()
        ):
            raise ValueError(
                f"Ruta de red inválida para {codigo}"
            )

        datos["ruta_red"] = ruta_red

    return sucursales


class Config:
    APP_NAME = os.getenv("APP_NAME", "consultaPlu")
    APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT = int(os.getenv("APP_PORT", 5000))

    SQLITE_PATH = os.getenv("SQLITE_PATH", "")

    CONNECTION_TIMEOUT = int(
        os.getenv("CONNECTION_TIMEOUT", 5)
    )

    SUCURSALES = cargar_sucursales()