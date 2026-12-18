"""Reporte en Markdown: se puede publicar como artefacto de CI o en un PR."""

from .evaluar import Resumen


def tabla_markdown(resumen: Resumen, filas: list[dict]) -> str:
    juez = f"{resumen.juez_promedio:.2f}" if resumen.juez_promedio is not None else "—"
    lineas = [
        "# Evaluación del agente de soporte",
        "",
        "| Métrica | Valor |",
        "| --- | --- |",
        f"| Casos | {resumen.casos} |",
        f"| F1 promedio | {resumen.f1_promedio:.3f} |",
        f"| Casos aprobados | {resumen.aprobados:.0%} |",
        f"| Acierto de tools | {resumen.acierto_tools:.0%} |",
        f"| Juez (1-5) | {juez} |",
        f"| Latencia p95 | {resumen.latencia_p95_ms:.0f} ms |",
        f"| Costo total | ${resumen.costo_total_usd:.6f} |",
        f"| Tokens | {resumen.tokens_totales} |",
        "",
        "## Casos",
        "",
        "| Caso | F1 | Tool | Latencia |",
        "| --- | --- | --- | --- |",
    ]
    for f in filas:
        tool = "✅" if f["tool_ok"] else "❌"
        lineas.append(f"| {f['id']} | {f['f1']:.2f} | {tool} | {f['latencia_ms']:.0f} ms |")
    return "\n".join(lineas) + "\n"
