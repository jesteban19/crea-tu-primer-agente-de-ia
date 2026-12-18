"""Errores del dominio: dicen qué salió mal en palabras del negocio."""


class SoporteError(Exception):
    """Base de todos los errores de la aplicación."""


class PedidoNoEncontradoError(SoporteError):
    def __init__(self, pedido_id: str) -> None:
        super().__init__(f"No existe el pedido {pedido_id}")
        self.pedido_id = pedido_id
