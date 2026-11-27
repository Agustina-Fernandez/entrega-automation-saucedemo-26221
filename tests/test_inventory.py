from selenium import webdriver
# Importaciones de pages
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
# Importaciones de utils
from utils.logger import logger

def test_visualizacion_products_y_elements(driver):
    try:
        logger.info("Iniciando la prueba de inventario...")
        # MÓDULO LOGIN
        # Creamos el objeto de login y usamos la funcion de login con datos correctos para ingresar al inventario donde estan los productos
        logger.info("Ingresando al sitio web de Sauce Demo")
        login_page = LoginPage(driver)

        # Ingresamos sesión con credenciales correctas
        logger.info("Ingresando credenciales correctas...")
        login_page.login("standard_user", "secret_sauce")
        logger.info("Inicio de sesión exitoso")

        # MÓDULO INVENTORY
        # Creamos el objeto de inventario
        logger.info("Ingresando al inventario de Sauce Demo...")
        inventory_page = InventoryPage(driver)

        # Validamos que el titulo y el logo sean correctos
        logger.info("Validando que el logo y el titulo sean correctos...")
        (logo, titulo) = inventory_page.obtener_titulo_y_logo()

        assert logo == "Swag Labs"
        logger.info("Prueba de logo exitosa")
        assert titulo == "Products"
        logger.info("Prueba de titulo exitosa")

        # Validamos que haya productos en el inventario
        logger.info("Obteniendo productos del inventario...")
        products = inventory_page.obtener_productos()

        assert len(products) > 0
        logger.info("Prueba de cantidad de productos mayor a 0 exitosa")

        # Validamos el nombre y el precio del primer producto
        logger.info("Validando nombre y precio del primer producto...")
        assert inventory_page.obtener_nombre_primer_prod() == "Sauce Labs Backpack"
        logger.info("Prueba de nombre exitosa")
        assert inventory_page.obtener_precio_primer_prod() == "$29.99"
        logger.info("Prueba de precio exitosa")

        # Verificamos que los elementos importantes de la interfaz esten presentes (menú, filtro, icono carrito)
        logger.info("Verificando que menu, filtro y carrito esten visibles...")
        assert inventory_page.menu_visible()
        logger.info("Prueba de menu exitosa")
        assert inventory_page.filtro_visible()
        logger.info("Prueba de filtro exitosa")
        assert inventory_page.carrito_visible()
        logger.info("Prueba de carrito exitosa")

    except Exception:
        logger.exception(f"Error durante la prueba de Inventario")
        raise # permite salir de la estructura de la prueba y cortar con la misma