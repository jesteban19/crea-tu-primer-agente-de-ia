"""Un fragmento de un documento de la tienda, con su fuente para poder citarla."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Fragmento:
    fuente: str
    texto: str
