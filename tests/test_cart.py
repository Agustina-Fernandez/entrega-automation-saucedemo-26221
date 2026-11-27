from selenium import webdriver
# Importaciones de carpeta pages
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
# Importaciones de carpeta utils
from utils.reader import read_products_json
from utils.logger import logger

def test_carrito(driver):
    try:
        logger.info("Iniciando la prueba del carrito...")
        # MÓDULO LOGIN
        # Creamos el objeto login e ingresamos a la página de Sauce Demo
        logger.info("Ingresando al sitio web de Sauce Demo")
        login_page = LoginPage(driver)

        # Ingresamos las credenciales correctas
        logger.info("Ingresando credenciales correctas...")
        login_page.login("standard_user", "secret_sauce")
        logger.info("Inicio de sesión exitoso")

        # MÓDULO INVENTORY
        # Creamos el objeto de inventario
        logger.info("Ingresando al inventario de Sauce Demo...")
        inventory_page = InventoryPage(driver)

        # Buscamos el primer producto del inventario
        logger.info("Obteniendo el primer producto del JSON...")
        producto = read_products_json()[0]

        # Añadimos el primer producto al carrito
        logger.info("Agregando el producto al carrito")
        inventory_page.agregar_producto(producto['nombre'])

        # Validamos que el contador del carrito haya aumentado
        logger.info("Validando incremento del contador del carrito")
        assert inventory_page.obtener_contador_carrito() == "1"
        logger.info("Contador del carrito aumentado correctamente")

        # Vamos al carrito a revisar que este el producto agregado
        logger.info("Ingresando al carrito para ver el producto...")
        inventory_page.ir_al_carrito()

        # MÓDULO CARRITO
        # Creamos el objeto de carrito
        cart_page = CartPage(driver)

        # Validamos que el nombre del producto que esta en el carrito sea el mismo que obtuvimos en el JSON
        logger.info("Validando nombre del producto del carrito contra el de JSON...")
        assert cart_page.obtener_nombre_producto() == producto['nombre']
        logger.info("Nombre validado correctamente")

        # Validamos que el precio del producto que esta en el carrito sea el mismo que del JSON
        logger.info("Validando precio del producto del carrito contra el de JSON...")
        assert cart_page.obtener_precio_producto() == producto['precio']
        logger.info("Precio validado correctamente")

        # Eliminamos el producto
        logger.info("Eliminando el producto del carrito...")
        cart_page.eliminar_producto()

        # Validamos que el producto ya no este en el carrito
        assert cart_page.producto_eliminado()
        logger.info("Producto eliminado del carrito correctamente")

    except Exception:
        logger.exception(f"Error durante la prueba de Carrito")
        raise # permite salir de la estructura de la prueba y cortar con la misma