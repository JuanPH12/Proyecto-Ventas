import pandas as pd

def extraer_datos():
    customers = pd.read_csv("datos/customers.csv")
    products = pd.read_csv("datos/products.csv")
    orders = pd.read_csv("datos/orders.csv")
    order_details = pd.read_csv("datos/order_details.csv")

    return customers, products, orders, order_details