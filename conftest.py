import pytest
from selenium import webdriver
import pathlib
import base64
import pytest_html

# Creamos un Fixture para reutilizar estos datos en todas las pruebas, ya que suelen repetirse estos pasos:
# 1. Iniciar navegador
# 2. Ir a la página de Sauce Demo con la URL
# 3. Cerrar navegador
@pytest.fixture
def driver():
    # Inicializamos el navegador
    driver = webdriver.Firefox()

    # Ingresamos a la página de Sauce Demo por su URL
    driver.get("https://www.saucedemo.com/")

    # yield driver = sirve para entender que antes de cerrar el navegador, se va a ejecutar el contenido que esta en el test 
    yield driver 

    # Cerrar navegador 
    driver.quit()


# Marcador para realizar capturas de pantalla en el momento exacto donde ocurre un error en la prueba
# Creamos la funcion que va a realizar las capturas de pantalla en el momento donde ocurra un error en la prueba
# El parametro item almacena toda la información de la prueba que se va a ejecutar
@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item,call):
    outcome = yield
    report = outcome.get_result() 

    # Validamos que solo cuando la prueba falle dentro del call, se hara una captura de pantalla del error
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        carpeta = pathlib.Path("reports/screenshots") # carpeta donde se van a almacenar los screen de error
                
        carpeta.mkdir(parents=True,exist_ok=True) # crea la carpeta si no existe, si existe entonces evita que se duplique


        if driver:

            archivo = carpeta / f"{item.name}.png" # capturamos la imagen del error en formato png
        
            driver.save_screenshot(str(archivo)) # aca capturamos la pantalla donde esta el error, sacamos la foto del error y guardamos el screenshot en la carpeta

            imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8") # preparamos la imagen para incrustarla en el HTML

            report.extras = [
                pytest_html.extras.png(imagen, name="Screenshot") # incrustamos la captura de pantalla al reporte
            ]
            