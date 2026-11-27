# Entrega – Automatización QA

## Propósito del proyecto

Este proyecto es un framework de automatización de pruebas que combina pruebas de interfaz web (UI) y pruebas de API.

- Las pruebas de UI se ejecutan sobre el sitio de práctica [Sauce Demo]("https://www.saucedemo.com/").
- Las pruebas de API se ejecutan sobre la API pública [ReqRes]("https://reqres.in/").

La idea es automatizar las pruebas que se repiten cada vez que se hacen cambios (pruebas de regresión), para ahorrar tiempo y asegurarse de que lo que ya funcionaba no se rompió. Cada ejecución genera un reporte HTML con capturas de pantalla de los errores y un archivo de logs para facilitar la depuración.

### Casos de prueba automatizados

#### UI (Selenium)

| Archivo | Prueba | Qué valida |
|---|---|---|
| `test_login.py` | `test_login` | Login con distintos usuarios leídos desde un CSV: acceso correcto al inventario con usuarios válidos y mensaje de error con credenciales inválidas (escenario negativo) |
| `test_login.py` | `test_login_campos_vacios` | Mensaje de error al intentar ingresar con usuario vacío, contraseña vacía o ambos vacíos |
| `test_inventory.py` | `test_visualizacion_products_y_elements` | Logo, título, cantidad de productos, nombre y precio del primer producto, y presencia del menú, el filtro y el ícono del carrito |
| `test_cart.py` | `test_carrito` | Flujo completo: login, agregar un producto, validar el contador, validar nombre y precio en el carrito (contra un JSON) y eliminar el producto verificando que el carrito quede vacío |

#### API(Requests)

| Prueba | Método | Qué valida |
|---|---|---|
| `test_obtener_usuario` | GET | Código 200, tipo JSON, estructura, contenido y tiempo de respuesta |
| `test_crear_usuario` | POST | Código 201, tipo JSON, estructura y contenido (con soft assertions) |
| `test_eliminar_usuario` | DELETE | Código 204, cuerpo vacío y tiempo de respuesta |
| `test_usuario_no_encontrado` | GET | 	Escenario de error: código 404 al pedir un usuario que no existe |

## Tecnologías utilizadas

El proyecto fue desarrollado utilizando las siguientes tecnologías y herramientas:

- **Python**: lenguaje utilizado para desarrollar los scripts de automatización.
- **Selenium WebDriver**: herramienta utilizada para automatizar la interacción con el navegador.
- **Pytest**: framework utilizado para ejecutar las pruebas y verificar si pasan o fallan.
- **pytest-html**: plugin utilizado para generar un reporte HTML con los resultados de las pruebas.
- **Firefox**: navegador donde se ejecutan las pruebas.
- **Visual Studio Code**: entorno de desarrollo utilizado para crear y ejecutar el proyecto.
- **Git**: sistema de control de versiones utilizado para registrar cambios.
- **Github**: plataforma web utilizada para alojar el proyecto.
- **pytest-check**: soft assertions, para ver todo lo que falla en una prueba sin que se detenga en el primer error.
- **Reqres**: api con la que se realizan las pruebas de APIs.
- **requests**: libreria para realizar peticiones GET, POST, PUT, PATCH y DELETE.

## Estructura del proyecto
```
Entrega/
├── tests/
│   ├── test_api.py
│   ├── test_cart.py
│   ├── test_inventory.py
│   └── test_login.py
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── utils/
│   ├── reader.py
│   └── logger.py
├── data/
│   ├── users.csv
│   └── products.json
├── reports/
│   ├── reporte.html
│   └── screenshots/
├── logs/
├── conftest.py
└── pytest.ini
```
### Descripción de los archivos y carpetas

**pytest.ini**
Contiene la configuración de Pytest utilizada en el proyecto. Permite definir el patrón de nombres de los archivos y funciones de prueba y configurar la generación automática del reporte HTML.

**conftest.py**
Contiene el fixture driver (abre y cierra el navegador en cada prueba) y la captura automática de pantalla cuando una prueba falla.

**data/**
Carpeta que contiene los archivos:  `users.csv` que contiene los usuarios de prueba para el login, y `products.json` que contiene los productos de la página con nombre y precio.

**pages/**
Carpeta que implementa el patrón de diseño Page Object Model (POM). Cada clase representa a una página, y cuentan con métodos para interactuar y separar la interacción de la web con las pruebas. Contiene los archivos: `login_page.py`, `inventory_page.py` y `cart_page.py`.

**tests/**
Carpeta que contiene los scripts de pruebas automatizadas:

- **test_login.py**: contiene pruebas para validar el inicio de sesión correcto, el ingreso con credenciales inválidas y el intento de inicio de sesión con campos vacíos.
- **test_inventory.py**: contiene pruebas para verificar la visualización de productos y la presencia de elementos importantes de la interfaz del catálogo.
- **test_cart.py**: contiene pruebas para agregar un producto al carrito, verificar que el producto se encuentre en el carrito y eliminarlo.

**utils/**
Carpeta que contiene los archivos: `reader.py` para leer los datos de los archivos en la carpeta **data**, y `logger.py` que configura el registro de los logs.

**logs/**
Carpeta donde se almacenan los archivos de logs por cada ejecución, con fecha y hora en el nombre.

**reports/**
Carpeta que contiene el archivo **reporte.html**, generado por Pytest mediante pytest-html, con el resultado de la ejecución de las pruebas. Cuenta con una carpeta `screenshots` donde se almacenan las capturas de pantalla de las pruebas que fallaron.

> Las carpetas `__pycache__` y `.pytest_cache` se crean automáticamente al ejecutar pytest.
> La carpeta `screenshots` se crea automáticamente cuando una prueba falla.

## Requisitos previos

- Tener **Python** instalado (se puede verificar con `python --version`).
- Tener **Firefox** instalado. **NOTA**: si no se tiene el navegador Firefox instalado, puede modificar la configuración del driver de `driver = webdriver.Firefox()`  a `driver = webdriver.Chrome()` o su navegador de preferencia.

## Instalación de dependencias

1. Clonar o descargar el proyecto y abrir una terminal dentro de la carpeta `entrega`.
2. Instalar las dependencias:

Para instalar pytest:

```bash
pip install pytest
```

Para instalar la herramienta que genera reportes HTML:

```bash
pip install pytest-html
```

Para instalar Selenium:

```bash
pip install selenium
```

Para instalar la herramienta de aserciones suaves(soft assertions):

```bash
pip install pytest-check
```

Para instalar la herramienta para hacer pruebas de APIs:

```bash
pip install requests
```

## Ejecución de las pruebas

Desde la carpeta raíz `entrega`, ejecutar:

Para ejecutar todos los tests:

```bash
pytest -v
```

Para ejecutar un archivo en particular:

```bash
pytest tests/test_login.py
```

Para ejecutar una sola prueba:

```bash
pytest tests/test_login.py::test_login
```

La configuración de `pytest.ini` ya incluye las opciones para mostrar el detalle de cada test (`-v -s`) y generar el reporte automáticamente.

## Reporte de resultados

Al finalizar la ejecución se genera el archivo `reports/reporte.html`. Para verlo, abrirlo con cualquier navegador: muestra qué pruebas pasaron, cuáles fallaron y el detalle de cada una.