"""Conjunto dorado: preguntas con la respuesta y la tool que esperamos."""

import json
from pathlib import Path

from pydantic import BaseModel


class Caso(BaseModel):
    id: str
    pregunta: str
    esperado: str
    tool_esperada: str | None = None


def cargar(ruta: Path) -> list[Caso]:
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    return [Caso.model_validate_json(linea) for linea in lineas if linea.strip()]


def guardar_resultados(ruta: Path, filas: list[dict]) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    texto = "\n".join(json.dumps(f, ensure_ascii=False) for f in filas) + "\n"
    ruta.write_text(texto, encoding="utf-8")
