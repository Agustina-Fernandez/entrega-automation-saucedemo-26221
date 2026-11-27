from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    # Método __init___(): para ejecutar el driver y establecer el tiempo de espera explicito
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)


    # Método obtener_nombre_producto(): para obtener el nombre del producto
    def obtener_nombre_producto(self):
        nombre_producto = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"inventory_item_name"))).text
        return nombre_producto


    # Método obtener_precio_producto(): para obtener el precio del producto
    def obtener_precio_producto(self):
        precio_producto = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"inventory_item_price"))).text
        return float(precio_producto.replace("$",""))

    # Método eliminar_producto(): para eliminar un producto del carrito al hacer click en Remove
    def eliminar_producto(self):
        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "cart_button"))).click()

    # Método producto_eliminado(): para verificar que se elimino el producto del carrito
    def producto_eliminado(self):
        return self.wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "cart_item")))