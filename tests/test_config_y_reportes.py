import json
from pathlib import Path

import pytest

from soporte.adaptadores.reportes import ExportadorCsv, ExportadorJson, generar_reporte
from soporte.config import ConfigError, cargar_config, enmascarar, exigir
from soporte.entrada.cli import main

RAIZ = Path(__file__).parents[1]


def test_config_desde_el_entorno(monkeypatch):
    monkeypatch.setenv("AVISOS_WEBHOOK_TOKEN", "token-super-secreto-9876")
    monkeypatch.setenv("SOPORTE_LOG_LEVEL", "debug")
    config = cargar_config(usar_dotenv=False)
    assert config.log_level == "DEBUG"
    assert "super-secreto" not in repr(config)
    assert enmascarar(config.avisos_token) == "****9876"


def test_un_secreto_obligatorio_falla_temprano():
    with pytest.raises(ConfigError, match="AVISOS_WEBHOOK_TOKEN"):
        exigir(None, "AVISOS_WEBHOOK_TOKEN")


def test_no_hay_secretos_versionados():
    assert ".env" in (RAIZ / ".gitignore").read_text().splitlines()
    for linea in (RAIZ / ".env.example").read_text().splitlines():
        if "TOKEN" in linea or "KEY" in linea:
            assert linea.endswith("="), f".env.example trae un valor real: {linea}"


def test_exportadores_intercambiables(servicio):
    pedidos = servicio.repo.listar()
    assert json.loads(generar_reporte(pedidos, ExportadorJson()))[0]["total"] == 50.0
    assert generar_reporte(pedidos, ExportadorCsv()).splitlines()[1].startswith("A1001,ana@")


def test_cli_reporte(capsys, datos):
    assert main(["reporte", "--formato", "json"], datos) == 0
    assert json.loads(capsys.readouterr().out)[1]["id"] == "A1002"


def test_validar_foundry():
    from soporte.config import Config, validar_foundry

    ok = Config(
        foundry_project_endpoint="https://r.services.ai.azure.com/api/projects/p", foundry_model="m"
    )
    assert validar_foundry(ok)[1] == "m"
    with pytest.raises(ConfigError, match="/api/projects/"):
        validar_foundry(
            Config(foundry_project_endpoint="https://r.openai.azure.com/", foundry_model="m")
        )
