import csv
import json

# funcion para abrir el archivo csv y retornar los datos que contiene el archivo
def read_users_csv():
    with open("data/users.csv", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)

# funcion para abrir el archivo json y retornar los datos que contiene el archivo
def read_products_json():
    with open("data/products.json") as file:
        return json.load(file)
