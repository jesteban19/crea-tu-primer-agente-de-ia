"""Servidor MCP local con el catálogo de productos.

Cualquier cliente MCP (Agent Framework, VS Code…) puede usarlo. Se ejecuta por stdio:
    uv run python -m soporte.adaptadores.mcp_catalogo
"""

import json
from pathlib import Path

from mcp.server.mcpserver import MCPServer

CATALOGO = Path("datos/productos.json")
servidor = MCPServer("catalogo-tienda-pixel")


@servidor.tool()
def buscar_producto(nombre: str) -> str:
    """Precio y disponibilidad de un producto del catálogo."""
    productos = json.loads(CATALOGO.read_text(encoding="utf-8"))
    datos = productos.get(nombre.strip().lower())
    if datos is None:
        return f"No vendemos '{nombre}'. Catálogo: {', '.join(productos)}."
    stock = f"{datos['stock']} unidades" if datos["stock"] else "agotado"
    return f"{nombre}: {datos['precio']:.2f} USD, {stock}."


if __name__ == "__main__":
    servidor.run()  # transporte stdio por defecto
