"""Adaptador simulado del modelo de lenguaje: responde con reglas, sin red ni costo."""


class ModeloSimulado:
    def __init__(self) -> None:
        self.mensajes: list[str] = []  # lo que recibió, para inspeccionarlo en tests

    async def completar(self, instrucciones: str, mensaje: str) -> str:
        self.mensajes.append(mensaje)
        pedidos = [linea for linea in mensaje.splitlines() if linea.startswith("Pedido ")]
        if not pedidos:
            return "¡Hola! Indícame tu número de pedido (por ejemplo A1001) y lo reviso."
        return "Esto es lo que encontré: " + "; ".join(pedidos)
