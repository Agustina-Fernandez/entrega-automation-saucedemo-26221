from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    # Método __init___(): para ejecutar el driver y establecer el tiempo de espera explicito
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)
        
    # Método obtener_titulo_y_catalogo(): para obtener el logo de la página actual y su titulo actual
    def obtener_titulo_y_logo(self):
        logo = self.driver.find_element(By.CLASS_NAME, "app_logo")
        titulo = self.driver.find_element(By.CSS_SELECTOR, "[data-test='title']")

        return logo.text, titulo.text

    # Método obtener_productos(): para obtener los productos y la cantidad de cuantos son
    def obtener_productos(self):
        productos = self.wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))

        return productos

    # Método obtener_nombre_primer_prod(): para obtener el nombre del primer producto
    def obtener_nombre_primer_prod(self):
        primer_producto = self.obtener_productos()[0]
        nombre_producto = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name")

        return nombre_producto.text

    # Método obtener_precio_primer_prod(): para obtener el precio del primer producto
    def obtener_precio_primer_prod(self):
        primer_producto = self.obtener_productos()[0]
        precio_producto = primer_producto.find_element(By.CLASS_NAME, "inventory_item_price")

        return precio_producto.text

    # Método menu_visible(): para verificar que el menu hamburguesa esta visible en la página
    def menu_visible(self):
        menu = self.driver.find_element(By.ID, "react-burger-menu-btn")

        return menu.is_displayed()
    
    # Método filtro_visible(): para verificar que el filtro esta visible en la página
    def filtro_visible(self):
        filtro = self.driver.find_element(By.CLASS_NAME, "product_sort_container")

        return filtro.is_displayed()

    # Método carrito_visible(): para verificar que el icono del carrito esta visible en la página
    def carrito_visible(self):
        icono_carrito = self.driver.find_element(By.CLASS_NAME, "shopping_cart_link")

        return icono_carrito.is_displayed()

    # Método agregar_producto(): para agregar un producto al carrito y cambiar su contador
    def agregar_producto(self,nombre):
        productos = self.obtener_productos()
        for producto in productos:
            nombre_producto = producto.find_element(By.CLASS_NAME,"inventory_item_name").text
            if nombre_producto == nombre:
                producto.find_element(By.CLASS_NAME,"btn_inventory").click()
                return
        raise AssertionError(f"No se encontró el producto")


    # Método obtener_contador_carrito(): para obtener el contador del carrito
    def obtener_contador_carrito(self):
        contador = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"shopping_cart_badge"))).text
        return contador


    # Método ir_al_carrito(): para hacer click en el icono del carrito y dirigirnos al mismo
    def ir_al_carrito(self):
        carrito = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))).click()
        return carrito