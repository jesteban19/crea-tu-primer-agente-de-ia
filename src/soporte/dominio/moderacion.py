"""El resultado de revisar un texto: ¿se permite? y, si no, por qué."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Veredicto:
    permitido: bool
    motivos: list[str] = field(default_factory=list)
