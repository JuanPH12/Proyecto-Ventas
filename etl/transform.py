import pandas as pd

def transformar(customers, products, orders, order_details):

    # Limpieza
    customers = customers.dropna().drop_duplicates()
    products = products.dropna().drop_duplicates()
    orders = orders.dropna().drop_duplicates()
    order_details = order_details.dropna().drop_duplicates()

    # DimCliente
    dim_cliente = customers[['CustomerID', 'FirstName', 'City', 'Country']].copy()
    dim_cliente.columns = ['CustomerID', 'Nombre', 'Ciudad', 'Pais']

    # DimProducto
    dim_producto = products[['ProductID', 'ProductName', 'Category', 'Price']].copy()
    dim_producto.columns = ['ProductID', 'Nombre', 'Categoria', 'Precio']

    # DimFecha
    orders['OrderDate'] = pd.to_datetime(orders['OrderDate'])
    dim_fecha = orders[['OrderDate']].drop_duplicates().copy()
    dim_fecha['FechaKey'] = dim_fecha['OrderDate'].dt.strftime('%Y%m%d').astype(int)
    dim_fecha['Año'] = dim_fecha['OrderDate'].dt.year
    dim_fecha['Mes'] = dim_fecha['OrderDate'].dt.month
    dim_fecha['Dia'] = dim_fecha['OrderDate'].dt.day

    # FactVentas
    fact = order_details.merge(orders, on='OrderID')
    fact['FechaKey'] = pd.to_datetime(fact['OrderDate']).dt.strftime('%Y%m%d').astype(int)

    return dim_cliente, dim_producto, dim_fecha, fact