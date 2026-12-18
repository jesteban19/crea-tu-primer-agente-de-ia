import ast
from pathlib import Path

from soporte.adaptadores.modelo_simulado import ModeloSimulado
from soporte.contenedor import construir
from soporte.entrada.cli import main

PAQUETE = Path(__file__).parents[1] / "src" / "soporte"

# Qué capas NO puede importar cada capa: las dependencias apuntan hacia adentro.
PROHIBIDO = {
    "dominio": {"aplicacion", "adaptadores", "entrada", "contenedor"},
    "aplicacion": {"adaptadores", "entrada", "contenedor"},
}


def imports_de(archivo: Path) -> set[str]:
    nombres = set()
    for nodo in ast.walk(ast.parse(archivo.read_text(encoding="utf-8"))):
        if isinstance(nodo, ast.ImportFrom) and nodo.module:
            nombres.update(parte for parte in nodo.module.split(".") if parte)
        elif isinstance(nodo, ast.Import):
            nombres.update(alias.name.split(".")[0] for alias in nodo.names)
    return nombres


def test_las_dependencias_apuntan_hacia_adentro():
    for capa, prohibidas in PROHIBIDO.items():
        for archivo in (PAQUETE / capa).glob("*.py"):
            invalidas = imports_de(archivo) & prohibidas
            assert not invalidas, f"{capa}/{archivo.name} importa {invalidas}"


async def test_la_consulta_le_da_contexto_al_modelo(datos):
    modelo = ModeloSimulado()
    app = construir(datos, modelo)
    respuesta = await app.consultas.responder("¿Puedo devolver el pedido a1001 o el A9999?")
    assert "Pedido A1001: entregado" in modelo.mensajes[-1]
    assert "Pedido A9999: no existe" in respuesta


async def test_sin_pedido_pide_el_numero(datos):
    respuesta = await construir(datos).consultas.responder("Hola")
    assert "número de pedido" in respuesta


def test_cli_preguntar(capsys, datos):
    assert main(["preguntar", "¿Cómo va A1002?"], datos) == 0
    assert "Pedido A1002: enviado" in capsys.readouterr().out
