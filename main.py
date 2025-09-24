import pandas as pd

# Cargar el archivo CSV generado
df = pd.read_csv("ventas_1000.csv", parse_dates=["FECHA"])

# 1. ¿Cuántos registros (ventas) hay en total?
print("Total de registros:", len(df))

# 2. ¿Cuántas ventas fueron 'Cerradas', 'Pendientes' y 'Canceladas'?
print("\nVentas por estado:")
print(df["ESTADO"].value_counts())

# 3. ¿Cuál es el valor total de ventas realizadas?
print("\nValor total de ventas:", df["VALOR_VENTA"].sum())

# 4. ¿Cuál es el promedio de comisión pagada por venta cerrada?
print("\nPromedio comisión en ventas cerradas:",
      df[df["ESTADO"] == "Cerrado"]["COMISION"].mean())

# 5. ¿Qué ciudad generó el mayor número de ventas cerradas?
print("\nCiudad con más ventas cerradas:")
print(df[df["ESTADO"] == "Cerrado"]["CIUDAD"].value_counts().head(1))

# 6. ¿Cuál es el valor total de ventas por ciudad?
print("\nValor total de ventas por ciudad:")
print(df.groupby("CIUDAD")["VALOR_VENTA"].sum())

# 7. ¿Cuáles son los 5 productos más vendidos (por número de registros)?
print("\nTop 5 productos más vendidos:")
print(df["PRODUCTO"].value_counts().head(5))

# 8. ¿Cuántos productos únicos fueron vendidos?
print("\nNúmero de productos únicos:", df["PRODUCTO"].nunique())

# 9. ¿Cuál es el vendedor con mayor número de ventas cerradas?
print("\nVendedor con más ventas cerradas:")
print(df[df["ESTADO"] == "Cerrado"]["VENDEDOR"].value_counts().head(1))

# 10. ¿Cuál es la venta con el mayor valor y qué cliente la realizó?
max_venta = df.loc[df["VALOR_VENTA"].idxmax()]
print("\nVenta con mayor valor:")
print(max_venta[["CLIENTE", "VALOR_VENTA"]])

# 11. ¿Existen ventas con valor o comisión nula o negativa?
print("\nVentas con valores nulos o negativos:")
print(df[(df["VALOR_VENTA"] <= 0) | (df["COMISION"] <= 0)])

# 12. ¿Cuál es la media de ventas por mes?
print("\nMedia de ventas por mes:")
print(df.groupby(df["FECHA"].dt.month)["VALOR_VENTA"].mean())

# 13. ¿Cuál fue el mes con más ventas cerradas?
print("\nMes con más ventas cerradas:")
print(df[df["ESTADO"] == "Cerrado"].groupby(df["FECHA"].dt.month).size().idxmax())

# 14. ¿Cuántas ventas se realizaron en cada trimestre del año?
print("\nVentas por trimestre:")
print(df.groupby(df["FECHA"].dt.to_period("Q")).size())

# 15. ¿Qué productos han sido vendidos en más de 3 ciudades diferentes?
print("\nProductos vendidos en más de 3 ciudades:")
print(df.groupby("PRODUCTO")["CIUDAD"].nunique()[lambda x: x > 3])

# 16. ¿Existen duplicados en los datos?
print("\nCantidad de duplicados:", df.duplicated().sum())

# 17. Eliminar filas con valores nulos en columnas clave
df_clean = df.dropna(subset=["CLIENTE", "PRODUCTO", "VALOR_VENTA"])
print("\nRegistros después de limpiar nulos:", len(df_clean))

# 18. Crear nueva columna UTILIDAD (95% del valor de venta)
df_clean["UTILIDAD"] = df_clean["VALOR_VENTA"] * 0.95
print("\nProducto con mayor utilidad total:")
print(df_clean.groupby("PRODUCTO")["UTILIDAD"].sum().idxmax())
