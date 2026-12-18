"""Caso de uso: responder la consulta de un cliente con ayuda de un modelo de lenguaje."""

import re

from ..dominio.errores import PedidoNoEncontradoError
from .puertos import ModeloDeLenguaje
from .servicio_pedidos import ServicioPedidos

INSTRUCCIONES = "Eres el asistente de soporte de una tienda. Responde breve y con amabilidad."
PATRON_PEDIDO = re.compile(r"\bA\d{4}\b", re.IGNORECASE)


class ResponderConsulta:
    def __init__(self, pedidos: ServicioPedidos, modelo: ModeloDeLenguaje) -> None:
        self.pedidos = pedidos
        self.modelo = modelo

    def contexto(self, pregunta: str) -> str:
        """Busca en la pregunta códigos de pedido y arma el contexto para el modelo."""
        lineas = []
        for codigo in PATRON_PEDIDO.findall(pregunta):
            try:
                p = self.pedidos.buscar(codigo)
                devolucion = "sí" if self.pedidos.puede_devolverse(p) else "no"
                lineas.append(
                    f"Pedido {p.id}: {p.estado}, total {p.total} USD, devolución: {devolucion}"
                )
            except PedidoNoEncontradoError:
                lineas.append(f"Pedido {codigo.upper()}: no existe")
        return "\n".join(lineas) or "Sin pedidos mencionados."

    async def responder(self, pregunta: str) -> str:
        mensaje = f"Contexto:\n{self.contexto(pregunta)}\n\nPregunta del cliente: {pregunta}"
        return await self.modelo.completar(INSTRUCCIONES, mensaje)
