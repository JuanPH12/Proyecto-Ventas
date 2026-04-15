import pyodbc

def conectar():
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=VentasDW;"
        "Trusted_Connection=yes;"
    )
    return conn