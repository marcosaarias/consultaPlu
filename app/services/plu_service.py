import re

from contextlib import closing
from app.database import conectar_db


def consultar_plu(sucursal, codigo):

    codigo = str(codigo).strip()

    if not re.fullmatch(r"[0-9]{1,6}", codigo):
        raise ValueError(
            "El código debe contener entre 1 y 6 dígitos"
        )

    # Completar con ceros a la izquierda
    codigo = codigo.zfill(6)

    consulta = """
        SELECT plu, nroplu
        FROM numplu
        WHERE nroplu = ?
    """

    with closing(conectar_db(sucursal)) as conexion:

        resultados = conexion.execute(
            consulta, (codigo,)
        ).fetchall()

        return [dict(fila) for fila in resultados]