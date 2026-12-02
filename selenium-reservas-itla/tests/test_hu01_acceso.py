"""HU-01: Acceso del coordinador al sistema."""
from tests.pages import LoginPage


def test_hu01_acceso_camino_feliz(driver, base_url):
    p = LoginPage(driver, base_url).abrir().iniciar_sesion("coordinador", "Lab#2026")
    assert driver.current_url.endswith("/reservas")
    assert p.texto("usuario-activo") == "coordinador"
    p.clic_y_esperar(p.el("btn-logout"))
    assert "/login" in driver.current_url


def test_hu01_acceso_negativo_credenciales_incorrectas(driver, base_url):
    p = LoginPage(driver, base_url).abrir().iniciar_sesion("coordinador", "otraClave")
    assert "Credenciales incorrectas" in p.texto("error-login")
    p.iniciar_sesion("", "")
    assert "Ingrese usuario y clave" in p.texto("error-login")


def test_hu01_acceso_limites_longitud_y_ruta_protegida(driver, base_url):
    p = LoginPage(driver, base_url).abrir()
    p.iniciar_sesion("u" * 20, "c" * 20)                 # límite válido: 20 caracteres
    assert "Credenciales incorrectas" in p.texto("error-login")
    p.iniciar_sesion("u" * 21, "c" * 21)                 # límite excedido: 21
    assert "máximo 20" in p.texto("error-login")
    driver.get(f"{base_url}/reservas/nueva")             # sin sesión -> login
    assert "/login" in driver.current_url
