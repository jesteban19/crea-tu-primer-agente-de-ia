"""Tools alojadas: corren en Azure AI Foundry, no en tu máquina."""

from agent_framework.foundry import FoundryChatClient


def herramientas_alojadas(client: FoundryChatClient) -> list:
    # Code Interpreter ejecuta Python en un sandbox; Web Search busca en internet.
    return [client.get_code_interpreter_tool(), client.get_web_search_tool()]
