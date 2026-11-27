# x-api-key: pub_95ecb6ae1d6ec5d109cfd77bd8bf80bea52281799a4b376de5487b41fa7f24cb
from utils.logger import logger

# importamos la liberia para realizar las peticiones a la api 
import requests
# importamos la libreria para hacer soft-asserts
import pytest_check as check

# funcion para capturar mediante una peticion GET, uno de los usuarios registrados en la api
def test_obtener_usuario():
    header = {
        "x-api-key": "pub_95ecb6ae1d6ec5d109cfd77bd8bf80bea52281799a4b376de5487b41fa7f24cb"
    }

    logger.info("Enviando peticion GET a la API para usuario id = 10...")
    # Creamos la peticion de tipo GET para solicitar el usuario con id = 10
    response = requests.get('https://reqres.in/api/users/10', headers=header)

    # Niveles de validación
    # NIVEL 1: STATUS CODE. Validamos que el codido de estado sea 200 OK
    status_code = response.status_code
    assert status_code == 200

    # NIVEL 2: HEADERS. Validamos que el contenido en el headers tenga tipo JSON
    assert "application/json" in response.headers['content-type']

    # NIVEL 3: ESTRUCTURA. Validamos que la variable almacene un diccionario, y que contenga ciertas claves
    data = response.json()

    assert isinstance(data,dict)

    assert "data" in data
    assert isinstance(data['data'],dict)

    assert "id" in data['data']
    assert "email" in data['data']
    assert "first_name" in data['data']
    assert "last_name" in data['data']

    # NIVEL 4: CONTENIDO. Validamos que los valores de las claves sean correctos
    assert data['data']['id'] == 10
    assert data['data']['email'] == "byron.fields@reqres.in"
    assert data['data']['first_name'] == "Byron"
    assert data['data']['last_name'] == "Fields"

    # NIVEL 5: TIEMPO DE RESPUESTA. 
    assert response.elapsed.total_seconds() < 3
    logger.info("Usuario encontrado exitosamente")


# funcion para crear mediante una peticion POST, un usuario en la api
def test_crear_usuario():
    header = {
        "x-api-key": "pub_95ecb6ae1d6ec5d109cfd77bd8bf80bea52281799a4b376de5487b41fa7f24cb"
    }

    # Creamos un diccionario modelo de un usuario para enviar en la peticion POST
    usuario = {
        "email": "lucas.bettini@gmail.com",
        "first_name": "Lucas",
        "last_name": "Bettini"
    }

    logger.info("Enviando peticion POST a la API para creacion de usuario...")
    # Creamos la peticion de tipo POST para crear un nuevo usuario en la api
    response = requests.post('https://reqres.in/api/users', headers=header, json=usuario)

    # Niveles de validación
    # NIVEL 1: STATUS CODE. Evaluar que el codigo de estado sea 201 CREATED
    assert response.status_code == 201

    # NIVEL 2: HEADERS. Evaluar que la respuesta sea de tipo JSON
    assert "application/json" in response.headers['content-type']

    # NIVEL 3: ESTRUCTURA. Evaluamos que el cuerpo contenga ciertas claves con soft asserts
    data = response.json()
    check.is_in("email",data)
    check.is_in("first_name",data)
    check.is_in("last_name",data)
    # assert "email" in data
    # assert "first_name" in data
    # assert "last_name" in data

    # NIVEL 4: CONTENIDO. Evaluamos que lo que contiene la peticion sea igual que el contenido de la plantilla usuario
    check.equal(data['email'],usuario['email'])
    check.equal(data['first_name'],usuario['first_name'])
    check.equal(data['last_name'],usuario['last_name'])
    # assert data['email'] == usuario['email']
    # assert data['first_name'] == usuario['first_name']
    # assert data['last_name'] == usuario['last_name']
    logger.info("Usuario creado exitosamente")


# funcion para eliminar mediante una peticion DELETE, uno de los usuarios registrados en la api
def test_eliminar_usuario():
    header = {
        "x-api-key": "pub_95ecb6ae1d6ec5d109cfd77bd8bf80bea52281799a4b376de5487b41fa7f24cb"
    }

    logger.info("Enviando peticion DELETE a la API para el usuario id = 10...")
    # Creamos la peticion de tipo DELETE para eliminar el usuario con id = 10
    response = requests.delete('https://reqres.in/api/users/10', headers=header)

    # Niveles de validación
    # NIVEL 1: STATUS CODE. Validamos que el codigo de estado sea 204 NO CONTENT
    assert response.status_code == 204

    # NIVEL 2: CONTENIDO. Validamos que el cuerpo de la respuesta este vacio
    assert response.text == ""

    # NIVEL 5: TIEMPO DE RESPUESTA. 
    assert response.elapsed.total_seconds() < 3
    logger.info("Usuario eliminado exitosamente")


# funcion para capturar mediante una peticion GET, un usuario no registrado en la api
def test_usuario_no_encontrado():
    header = {
        "x-api-key": "pub_95ecb6ae1d6ec5d109cfd77bd8bf80bea52281799a4b376de5487b41fa7f24cb"
    }

    logger.info("Enviando peticion GET a la API para usuario id = 200...")
    # Creamos la peticion de tipo GET para solicitar el usuario con id = 200
    response = requests.get('https://reqres.in/api/users/200', headers=header)

    # NIVEL 1: STATUS CODE. Validamos que el codigo de estado sea 404 NOT FOUND
    assert response.status_code == 404
    logger.info("Usuario no encontrado")