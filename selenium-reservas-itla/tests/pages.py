"""Page Object Model de la aplicación de reservas."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class BasePage:
    def __init__(self, driver, base_url):
        self.d, self.base = driver, base_url

    def el(self, id_):
        return self.d.find_element(By.ID, id_)

    def existe(self, id_):
        return bool(self.d.find_elements(By.ID, id_))

    def texto(self, id_):
        return self.el(id_).text

    def clic_y_esperar(self, elemento):
        """Hace clic y espera a que cargue la página nueva.
        Sin esta espera, el siguiente paso de la prueba puede cancelar el envío del formulario."""
        antigua = self.d.find_element(By.TAG_NAME, "html")
        elemento.click()
        WebDriverWait(self.d, 10).until(EC.staleness_of(antigua))

    def escribir(self, id_, txt):
        e = self.el(id_)
        e.clear()
        e.send_keys(txt)


class LoginPage(BasePage):
    def abrir(self):
        self.d.get(f"{self.base}/login")
        return self

    def iniciar_sesion(self, usuario, clave):
        self.escribir("usuario", usuario)
        self.escribir("clave", clave)
        self.clic_y_esperar(self.el("btn-login"))
        return self


class AgendaPage(BasePage):
    def abrir(self):
        self.d.get(f"{self.base}/reservas")
        return self

    def col(self, clase):
        return [e.text for e in self.d.find_elements(By.CSS_SELECTOR, f"td.{clase}")]

    def filtrar(self, lab="", solo_proyector=False):
        Select(self.el("filtro-lab")).select_by_value(lab)
        chk = self.el("filtro-proyector")
        if chk.is_selected() != solo_proyector:
            chk.click()
        self.clic_y_esperar(self.el("btn-filtrar"))
        return self

    def limpiar(self):
        self.clic_y_esperar(self.el("btn-limpiar"))
        return self

    def historial(self):
        return [e.text for e in self.d.find_elements(By.CSS_SELECTOR, "li.cancelacion")]


class ReservaForm(BasePage):
    def nueva(self):
        self.d.get(f"{self.base}/reservas/nueva")
        return self

    def editar(self, rid):
        self.d.get(f"{self.base}/reservas/{rid}/editar")
        return self

    def llenar(self, solicitante, lab, fecha, hora, duracion, personas, proyector=False):
        self.escribir("solicitante", solicitante)
        Select(self.el("lab")).select_by_value(lab)
        # <input type="date"> depende del idioma del navegador: se fija por JavaScript
        self.d.execute_script(
            "arguments[0].value = arguments[1];", self.el("fecha"), fecha)
        Select(self.el("hora")).select_by_value(str(hora))
        self.el(f"dur-{duracion}").click()
        self.escribir("personas", str(personas))
        chk = self.el("proyector")
        if chk.is_selected() != proyector:
            chk.click()
        return self

    def guardar(self):
        self.clic_y_esperar(self.el("btn-guardar"))
        return self

    def errores(self):
        return self.texto("errores") if self.existe("errores") else ""


class CancelarPage(BasePage):
    def abrir(self, rid):
        self.d.get(f"{self.base}/reservas/{rid}/cancelar")
        return self

    def confirmar(self, motivo):
        self.escribir("motivo", motivo)
        self.clic_y_esperar(self.el("btn-confirmar"))
        return self
