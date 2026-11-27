import pathlib
from datetime import datetime
import logging

# Carpeta donde se van a almacenar los logs de las pruebas
logs_dir = pathlib.Path("logs")
logs_dir.mkdir(exist_ok=True) # crea la carpeta, si ya existe entonces evita que se cree otra vez

# Utilizamos el módulo datetime para dejar la fecha y hora en que se ejecutó una prueba
timestamp = datetime.now().strftime("%d%m%Y_%H%M%S") # Lo pasamos a formato string (texto) para...

# Configuramos el logger para registrar lo que ocurre en las pruebas
logging.basicConfig(
    filename = logs_dir / f"log_{timestamp}.log",
    level = logging.INFO, # va a registrar eventos de INFO y superiores como WARNING, ERROR y CRITICAL
    format = "%(asctime)s %(levelname)s %(name)s - %(message)s", # definimos como se van a escribir las lineas en nuestro archivo. Tendrá hora y fecha, nivel del mensaje, nombre del archivo y mensaje
    force = True # Para forzar que use esta configuración a la hora de registrar los logs
)

logger = logging.getLogger("talento_tech") # nombre que se va a generar cuando se cree cada mensaje