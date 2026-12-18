import ast
from pathlib import Path

PAQUETE = Path(__file__).parents[1] / "src" / "soporte"

# Qué capas NO puede importar cada capa: las dependencias apuntan hacia adentro.
PROHIBIDO = {
    "dominio": {"aplicacion", "adaptadores", "entrada", "contenedor", "agent_framework", "azure"},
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
