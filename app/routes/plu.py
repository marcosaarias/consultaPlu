import sqlite3

from flask import Blueprint, render_template, jsonify, current_app
from app.config import Config
from app.services.plu_service import consultar_plu


plu_bp = Blueprint("plu", __name__)


@plu_bp.route("/")
def index():

    sucursales = [
        {
            "codigo": codigo,
            "nombre": datos["nombre"]
        }
        for codigo, datos in Config.SUCURSALES.items()
    ]

    return render_template(
        "index.html",
        sucursales=sucursales
    )


@plu_bp.route("/api/plu/<sucursal>/<codigo>")
def buscar_plu(sucursal, codigo):

    sucursal = sucursal.upper().strip()

    try:

        resultados = consultar_plu(sucursal, codigo)

        if not resultados:
            return jsonify({
                "success": False,
                "message": "Código no encontrado",
                "sucursal": sucursal
            }), 404

        return jsonify({
            "success": True,
            "sucursal": sucursal,
            "resultados": resultados
        })

    except ValueError as error:

        return jsonify({
            "success": False,
            "message": str(error)
        }), 400

    except (OSError, sqlite3.Error):

        current_app.logger.warning(
            "Error de acceso a SQLite en sucursal %s",
            sucursal
        )

        return jsonify({
            "success": False,
            "message": "Base de datos no disponible"
        }), 503

    except Exception:

        current_app.logger.error(
            "Error interno durante la consulta PLU"
        )

        return jsonify({
            "success": False,
            "message": "Error interno del sistema"
        }), 500


@plu_bp.route("/health")
def health():

    return jsonify({
        "status": "ok",
        "application": "consultaPlu"
    })