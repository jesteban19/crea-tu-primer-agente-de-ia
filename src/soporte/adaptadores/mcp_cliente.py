"""Adaptador: conecta el agente con el servidor MCP del catálogo."""

import sys
from pathlib import Path

from agent_framework import MCPStdioTool


def conectar_catalogo(directorio: Path = Path(".")) -> MCPStdioTool:
    # Lanza el servidor como subproceso con el mismo Python del entorno virtual.
    return MCPStdioTool(
        name="catalogo",
        command=sys.executable,
        args=["-m", "soporte.adaptadores.mcp_catalogo"],
        cwd=str(directorio),
    )
