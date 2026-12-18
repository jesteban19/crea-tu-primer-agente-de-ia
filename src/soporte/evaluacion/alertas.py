"""Umbrales: si la calidad baja o el costo sube, el pipeline falla."""

from dataclasses import dataclass

from .evaluar import Resumen


@dataclass(frozen=True)
class Umbrales:
    f1_min: float = 0.5
    aprobados_min: float = 0.75
    tools_min: float = 0.9
    juez_min: float = 3.5
    latencia_p95_max_ms: float = 8000
    costo_max_usd: float = 0.05


def revisar(resumen: Resumen, u: Umbrales = Umbrales()) -> list[str]:
    alertas = []
    if resumen.f1_promedio < u.f1_min:
        alertas.append(f"F1 promedio {resumen.f1_promedio:.2f} < {u.f1_min}")
    if resumen.aprobados < u.aprobados_min:
        alertas.append(f"Casos aprobados {resumen.aprobados:.0%} < {u.aprobados_min:.0%}")
    if resumen.acierto_tools < u.tools_min:
        alertas.append(f"Acierto de tools {resumen.acierto_tools:.0%} < {u.tools_min:.0%}")
    if resumen.juez_promedio is not None and resumen.juez_promedio < u.juez_min:
        alertas.append(f"Juez {resumen.juez_promedio:.2f} < {u.juez_min}")
    if resumen.latencia_p95_ms > u.latencia_p95_max_ms:
        alertas.append(
            f"Latencia p95 {resumen.latencia_p95_ms:.0f} ms > {u.latencia_p95_max_ms:.0f}"
        )
    if resumen.costo_total_usd > u.costo_max_usd:
        alertas.append(f"Costo ${resumen.costo_total_usd:.4f} > ${u.costo_max_usd}")
    return alertas


def codigo_de_salida(alertas: list[str]) -> int:
    """0 = todo bien; 1 = hay alertas (CI marca el job en rojo)."""
    return 1 if alertas else 0
