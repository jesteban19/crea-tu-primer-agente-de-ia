"""Group chat: el comité de reembolsos debate por turnos antes de decidir."""

from agent_framework import Workflow
from agent_framework.orchestrations import GroupChatBuilder, GroupChatState

from .miembros import FabricaCliente, crear_miembro

TURNOS = ["defensor", "auditor"]


def elegir_siguiente(estado: GroupChatState) -> str:
    # Alterna: defensor, auditor, defensor, auditor…
    return TURNOS[estado.current_round % len(TURNOS)]


def crear_comite(fabrica: FabricaCliente, rondas: int = 4) -> Workflow:
    return GroupChatBuilder(
        participants=[crear_miembro(n, fabrica) for n in TURNOS],
        selection_func=elegir_siguiente,
        max_rounds=rondas,
        intermediate_output_from="all",
    ).build()


async def deliberar(workflow: Workflow, caso: str) -> list[tuple[str, str]]:
    """Devuelve el debate como (quién, qué dijo), en orden."""
    resultado = await workflow.run(caso)
    # Cada turno llega como un evento "intermediate" del agente que habló.
    return [(e.executor_id, e.data.text) for e in resultado if e.type == "intermediate"]
