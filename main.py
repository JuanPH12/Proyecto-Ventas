from db.conexion import conectar
from etl.extract import extraer_datos
from etl.transform import transformar
from etl.load import cargar

def main():
    conn = conectar()

    customers, products, orders, order_details = extraer_datos()

    dim_cliente, dim_producto, dim_fecha, fact = transformar(
        customers, products, orders, order_details
    )

    cargar(conn, dim_cliente, dim_producto, dim_fecha, fact)

    conn.close()
    print("ETL COMPLETO")

if __name__ == "__main__":
    main()