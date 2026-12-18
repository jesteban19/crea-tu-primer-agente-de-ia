"""Adaptador: búsqueda por palabras clave en archivos Markdown (para aprender RAG sin nube)."""

import re
import unicodedata
from pathlib import Path

from ..dominio.conocimiento import Fragmento

# Palabras que no aportan a la búsqueda.
VACIAS = frozenset(
    {
        "de", "la", "el", "los", "las", "un", "una", "y", "o", "en", "que", "se",
        "con", "por", "para", "como", "cual", "hay", "mi", "me", "es", "al", "del",
        "a", "lo", "si", "mis", "tengo", "puedo", "cuanto", "cuantos", "cuantas",
        "tiene", "sus",
    }
)  # fmt: skip


def palabras(texto: str) -> set[str]:
    plano = unicodedata.normalize("NFD", texto.lower()).encode("ascii", "ignore").decode()
    return {p for p in re.findall(r"[a-z0-9]+", plano) if len(p) > 2 and p not in VACIAS}


class ConocimientoEnArchivos:
    def __init__(self, carpeta: Path) -> None:
        self.fragmentos = [
            Fragmento(a.name, " ".join(a.read_text(encoding="utf-8").split()))
            for a in sorted(carpeta.glob("*.md"))
        ]

    def buscar(self, consulta: str, top_k: int = 2) -> list[Fragmento]:
        clave = palabras(consulta)
        puntuados = [(len(clave & palabras(f.texto)), f) for f in self.fragmentos]
        relevantes = sorted((par for par in puntuados if par[0] > 0), key=lambda par: -par[0])
        return [f for _, f in relevantes[:top_k]]
