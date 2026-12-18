"""Secuencial: el redactor escribe el correo y el revisor ajusta el tono."""

from pathlib import Path

from agent_framework import FileCheckpointStorage, Workflow
from agent_framework.orchestrations import SequentialBuilder

from .miembros import FabricaCliente, crear_miembro


def crear_redaccion(fabrica: FabricaCliente, checkpoints: Path | None = None) -> Workflow:
    participantes = [crear_miembro(n, fabrica) for n in ("redactor", "revisor")]
    # Con checkpoints, el estado se guarda tras cada paso y el workflow puede retomarse.
    almacen = FileCheckpointStorage(checkpoints) if checkpoints else None
    return SequentialBuilder(participants=participantes, checkpoint_storage=almacen).build()


async def redactar_correo(workflow: Workflow, caso: str) -> str:
    resultado = await workflow.run(caso)
    return resultado.get_outputs()[-1].text
