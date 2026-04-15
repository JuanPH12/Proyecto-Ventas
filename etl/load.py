import pandas as pd

def cargar(conn, dim_cliente, dim_producto, dim_fecha, fact):
    cursor = conn.cursor()
    cursor.fast_executemany = True

    # DimCliente
    cursor.executemany("""
    INSERT INTO DimCliente (CustomerID, Nombre, Ciudad, Pais)
    VALUES (?, ?, ?, ?)
    """, dim_cliente.values.tolist())

    conn.commit()
    print("✅ DimCliente")

    # DimProducto
    cursor.executemany("""
    INSERT INTO DimProducto (ProductID, Nombre, Categoria, Precio)
    VALUES (?, ?, ?, ?)
    """, dim_producto.values.tolist())

    conn.commit()
    print("✅ DimProducto")

    # DimFecha
    cursor.executemany("""
    INSERT INTO DimFecha (FechaKey, Fecha, Año, Mes, Dia)
    VALUES (?, ?, ?, ?, ?)
    """, dim_fecha[['FechaKey','OrderDate','Año','Mes','Dia']].values.tolist())

    conn.commit()
    print("✅ DimFecha")

    # 🔑 Lookup keys
    dim_cliente_sql = pd.read_sql("SELECT ClienteKey, CustomerID FROM DimCliente", conn)
    dim_producto_sql = pd.read_sql("SELECT ProductoKey, ProductID FROM DimProducto", conn)

    fact = fact.merge(dim_cliente_sql, on='CustomerID')
    fact = fact.merge(dim_producto_sql, on='ProductID')

    fact_final = fact[['ClienteKey','ProductoKey','FechaKey','Quantity','TotalPrice']].copy()
    fact_final.columns = ['ClienteKey','ProductoKey','FechaKey','Cantidad','Total']

    # FactVentas
    cursor.executemany("""
    INSERT INTO FactVentas (ClienteKey, ProductoKey, FechaKey, Cantidad, Total)
    VALUES (?, ?, ?, ?, ?)
    """, fact_final.values.tolist())

    conn.commit()
    print("✅ FactVentas")