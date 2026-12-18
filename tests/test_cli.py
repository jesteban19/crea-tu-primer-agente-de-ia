from soporte.entrada.cli import main, saludo


def test_saludo_incluye_la_tienda():
    assert saludo("Tienda Pixel").startswith("Hola, soy el asistente de soporte de Tienda Pixel")


def test_lee_el_nombre_desde_el_entorno(monkeypatch, capsys, datos):
    monkeypatch.setenv("TIENDA_NOMBRE", "Retro Store")
    assert main([], datos) == 0
    assert "Retro Store" in capsys.readouterr().out


def test_comandos_de_pedidos(capsys, datos):
    assert main(["pedido", "a1002"], datos) == 0
    assert "A1002 · enviado · 135.50 USD" in capsys.readouterr().out
    assert main(["pedido", "A9999"], datos) == 1
    assert "No existe el pedido A9999" in capsys.readouterr().out
    assert main(["avisar"], datos) == 0
    assert "beto@correo.com" in capsys.readouterr().out


def test_cli_preguntar_con_cliente_simulado(capsys, datos):
    from fakes import ScriptedChatClient

    assert (
        main(
            ["preguntar", "¿Abren el sábado?"], datos, ScriptedChatClient("No, de lunes a viernes.")
        )
        == 0
    )
    assert "No, de lunes a viernes." in capsys.readouterr().out


def test_cli_sin_config_de_foundry_explica_que_falta(monkeypatch, capsys, datos):
    monkeypatch.setattr("soporte.config.load_dotenv", lambda: None)
    monkeypatch.delenv("FOUNDRY_PROJECT_ENDPOINT", raising=False)
    assert main(["preguntar", "hola"], datos) == 2
    assert "FOUNDRY_PROJECT_ENDPOINT" in capsys.readouterr().out


def test_la_app_de_produccion_se_compone(monkeypatch, datos):
    from fakes import ScriptedChatClient

    from soporte.entrada import servidor

    monkeypatch.setenv("SOPORTE_DATOS", str(datos))
    monkeypatch.setattr(
        "soporte.adaptadores.foundry.crear_cliente_foundry", lambda config: ScriptedChatClient("ok")
    )
    rutas = {ruta.path for ruta in servidor.crear_app_produccion().routes}
    assert {"/salud", "/chat", "/chat/{session_id}/aprobacion"} <= rutas
