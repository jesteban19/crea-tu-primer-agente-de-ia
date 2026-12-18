"""Function tools: funciones que el modelo puede pedir ejecutar."""

from typing import Annotated

from agent_framework import FunctionTool, tool
from pydantic import Field

from ..dominio.errores import PedidoNoEncontradoError
from .servicio_pedidos import ServicioPedidos

CodigoPedido = Annotated[str, Field(description="Código del pedido, por ejemplo A1001")]


def crear_herramientas(pedidos: ServicioPedidos) -> list[FunctionTool]:
    """Las tools se crean a partir del servicio: así usan los mismos datos y reglas."""

    @tool
    def consultar_pedido(pedido_id: CodigoPedido) -> str:
        """Devuelve el estado, la fecha y el total de un pedido."""
        try:
            pedido = pedidos.buscar(pedido_id)
        except PedidoNoEncontradoError:
            return f"No existe el pedido {pedido_id}. Pide al cliente que revise el código."
        productos = ", ".join(f"{linea.cantidad} x {linea.producto}" for linea in pedido.lineas)
        return (
            f"Pedido {pedido.id}: {pedido.estado}, {pedido.fecha}, {productos}, "
            f"total {pedido.total:.2f} USD."
        )

    @tool
    def pedidos_del_cliente(
        correo: Annotated[str, Field(description="Correo electrónico del cliente")],
    ) -> str:
        """Lista los pedidos de un cliente, del más reciente al más antiguo."""
        lista = pedidos.de_cliente(correo)
        if not lista:
            return f"No hay pedidos asociados a {correo}."
        return "\n".join(f"{p.id}: {p.estado}, {p.total:.2f} USD" for p in lista)

    @tool
    def verificar_devolucion(pedido_id: CodigoPedido) -> str:
        """Indica si un pedido todavía se puede devolver según la política de 30 días."""
        try:
            pedido = pedidos.buscar(pedido_id)
        except PedidoNoEncontradoError:
            return f"No existe el pedido {pedido_id}."
        ok = pedidos.puede_devolverse(pedido)
        return f"El pedido {pedido.id} {'sí' if ok else 'no'} se puede devolver."

    @tool(approval_mode="always_require")
    def solicitar_reembolso(
        pedido_id: CodigoPedido,
        motivo: Annotated[str, Field(description="Motivo que dio el cliente", max_length=200)],
    ) -> str:
        """Registra un reembolso. Mueve dinero: siempre requiere la aprobación de una persona."""
        try:
            return pedidos.solicitar_reembolso(pedido_id, motivo)
        except PedidoNoEncontradoError:
            return f"No existe el pedido {pedido_id}."

    return [consultar_pedido, pedidos_del_cliente, verificar_devolucion, solicitar_reembolso]
