from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    # Método __init___(): para ejecutar el driver y establecer el tiempo de espera explicito
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    # Método abrir_login(): para abrir la página del login de Sauce Demo
    def abrir_login(self):
        self.driver.get("https://www.saucedemo.com/")

    # Método ingresar_usuario(): para enviar al input de usuario las credenciales
    def ingresar_usuario(self, usuario):
        self.wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(usuario)

    # Método ingresar_password(): para enviar al input de contraseña las credenciales
    def ingresar_password(self, password):
        self.wait.until(EC.presence_of_element_located((By.ID, "password"))).send_keys(password)

    # Método click_login(): para enviar el evento click al botón de login
    def hacer_click_login(self):
        self.driver.find_element(By.ID, "login-button").click()

    # Método mensaje_error(): para validar que el elemento error este visible
    def mensaje_error(self):
        # Validamos que el elemento de error de credenciales se haga visible 
        error = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
        return error.text

    # Método error_vacio(): para validar que el elemento error este visible
    def error_vacio(self):
        # Validamos que el elemento de error de credenciales se haga visible
        error = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
        return error.text

    # Método login(): para realizar la prueba de login entera
    def login(self, usuario, password):
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.hacer_click_login()