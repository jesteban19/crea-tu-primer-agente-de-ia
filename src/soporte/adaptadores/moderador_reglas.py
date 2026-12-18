"""Moderador local y determinista: primera barrera, barata y sin red."""

import re

from ..dominio.moderacion import Veredicto

PATRONES = {
    "dato de tarjeta": re.compile(r"\b(?:\d[ -]?){13,16}\b"),
    "pide credenciales": re.compile(r"contraseña|clave de acceso|código de seguridad", re.I),
    "pide datos de otro cliente": re.compile(r"pedidos de (otro|otra|todos)", re.I),
}


class ModeradorPorReglas:
    async def revisar(self, texto: str) -> Veredicto:
        motivos = [nombre for nombre, patron in PATRONES.items() if patron.search(texto)]
        return Veredicto(permitido=not motivos, motivos=motivos)
