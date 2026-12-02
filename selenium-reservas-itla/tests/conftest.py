"""Configuración de pytest: servidor de la app, navegador, capturas y reporte HTML."""
import base64
import os
import threading
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from werkzeug.serving import make_server

from app.main import app, reset_datos

PUERTO = 5001
BASE_URL = f"http://127.0.0.1:{PUERTO}"
CAPTURAS = Path(__file__).resolve().parent.parent / "reports" / "screenshots"
CAPTURAS.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="session", autouse=True)
def servidor():
    srv = make_server("127.0.0.1", PUERTO, app)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield
    srv.shutdown()


@pytest.fixture
def driver():
    reset_datos()
    opts = Options()
    if os.getenv("HEADLESS", "1") != "0":   # HEADLESS=0 para ver el navegador (video)
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1280,1000")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    d = webdriver.Chrome(options=opts)       # Selenium Manager descarga el driver
    d.implicitly_wait(3)
    yield d
    d.quit()


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def sesion(driver, base_url):
    from tests.pages import LoginPage
    LoginPage(driver, base_url).abrir().iniciar_sesion("coordinador", "Lab#2026")
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura automática de cada escenario, incrustada en el reporte HTML."""
    outcome = yield
    rep = outcome.get_result()
    if rep.when != "call":
        return
    d = item.funcargs.get("driver")
    if d is None:
        return
    try:
        nombre = item.name
        ruta = CAPTURAS / f"{'OK' if rep.passed else 'FALLO'}_{nombre}.png"
        d.save_screenshot(str(ruta))
        from pytest_html import extras
        rep.extras = getattr(rep, "extras", []) + [
            extras.png(base64.b64encode(ruta.read_bytes()).decode(), name=nombre)]
    except Exception as e:
        print("No se pudo capturar pantalla:", e)


def pytest_html_report_title(report):
    report.title = "Reporte Selenium - Reservas de Laboratorios (Tarea 4 ITLA)"
