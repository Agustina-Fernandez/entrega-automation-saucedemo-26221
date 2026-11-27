# importamos la clase LoginPage para poder utilizar las funciones 
from pages.login_page import LoginPage
import pytest

# importamos la funcion que retorna los usuarios de prueba 
from utils.reader import read_users_csv
# importamos la funcion para crear los logs
from utils.logger import logger

@pytest.mark.parametrize(
        "data", read_users_csv()
)
def test_login(driver,data):
    try:
        # Hacemos un log con el mensaje de que estamos iniciando una prueba
        logger.info("Iniciando prueba de login...")

        # Abrimos el navegador e ingresamos a la página de Sauce Demo
        logger.info("Ingresando al sitio web de Sauce Demo")
        login_user = LoginPage(driver)

        # Enviamos los datos del csv a los inputs de nombre y contraseña, y el evento click al botón de login
        logger.info("Ingresando credenciales...")
        login_user.login(data["usuario"], data["password"])

        logger.info("Validando ingreso...")
        if data["tipo_usuario"] == "True":
            # Validamos que el usuario se encuentre en la URL del catálogo luego del click en el botón login
            assert "/inventory.html" in driver.current_url
            logger.info("Inicio de sesión exitoso")
        elif data["tipo_usuario"] == "False":
            # Obtenemos el mensaje de error en tipo texto
            error_message = login_user.mensaje_error()
            # Validamos que el mensaje de error sea correcto
            assert error_message == "Epic sadface: Username and password do not match any user in this service"
            logger.info("Inicio de sesión fallido por credenciales incorrectas")

    except Exception:
        logger.exception("Error durante la prueba de Login")
        raise # permite salir de la estructura de la prueba y cortar con la misma


@pytest.mark.parametrize(
        "usuario, password",
        [
            ("", "secret_sauce"), # usuario vacio
            ("standard_user", ""), # password vacio
            ("", "") # usuario y password vacios
        ]
)
def test_login_campos_vacios(driver, usuario, password):
    try:
        logger.info("Iniciando prueba de login con campos vacios...")

        # Abrimos el navegador e ingresamos a la página de Sauce Demo
        logger.info("Ingresando al sitio web de Sauce Demo")
        login_user = LoginPage(driver)
    
        # Enviamos los datos vacios a los inputs de nombre y contraseña, y el evento click al botón de login
        logger.info("Ingresando credenciales...")
        login_user.login(usuario, password) 

        # Validamos que la URL donde se encuentre en usuario sea la del login
        logger.info("Validando ingreso...")
        assert "https://www.saucedemo.com/" in driver.current_url
        logger.info("Prueba de URL exitosa")

        # Obtenemos el mensaje de error en tipo texto
        logger.info("Obteniendo mensaje de error...")
        mensaje_error = login_user.error_vacio()

        # Validamos que el mensaje de error sea correcto
        assert "Epic sadface" in mensaje_error
        logger.info("Prueba de mensaje de error exitosa")

    except Exception:
        logger.exception("Error durante la prueba de Login con Campos Vacios")
        raise # permite salir de la estructura de la prueba y cortar con la misma