import pandas as pd

df = pd.read_csv('ventas_1000.csv')

total_registros = len(df)
print("Total de registros:", total_registros)

ventas_estado = df["ESTADO"].value_counts()
print("\nVentas por estado:\n", ventas_estado)

valor_total_ventas = df["VALOR_VENTA"].sum()
print("\nValor total de ventas:", valor_total_ventas)

promedio_comision_cerrada = df[df["ESTADO"] == "Cerrado"]["COMISION"].mean()
print("\nPromedio de comisión (ventas cerradas):", promedio_comision_cerrada)

ciudad_mas_ventas_cerradas = df[df["ESTADO"] == "Cerrado"]["CIUDAD"].value_counts().idxmax()
print("\nCiudad con más ventas cerradas:", ciudad_mas_ventas_cerradas)

ventas_por_ciudad = df.pivot_table(values="VALOR_VENTA", index="CIUDAD", aggfunc="sum")
print("\nValor total de ventas por ciudad:\n", ventas_por_ciudad)

productos_top5 = df["PRODUCTO"].value_counts().head(5)
print("\nTop 5 productos más vendidos:\n", productos_top5)

productos_unicos = df["PRODUCTO"].nunique()
print("\nNúmero de productos únicos:", productos_unicos)

mejor_vendedor = df[df["ESTADO"] == "Cerrado"]["VENDEDOR"].value_counts().idxmax()
print("\nVendedor con más ventas cerradas:", mejor_vendedor)

venta_max = df.loc[df["VALOR_VENTA"].idxmax(), ["CLIENTE", "VALOR_VENTA"]]
print("\nVenta de mayor valor:\n", venta_max)

ventas_invalidas = df[(df["VALOR_VENTA"] <= 0) | (df["COMISION"] < 0)]
print("\nVentas inválidas:\n", ventas_invalidas)

df["FECHA"] = pd.to_datetime(df["FECHA"])
ventas_por_mes = df.pivot_table(values="VALOR_VENTA", index=df["FECHA"].dt.month, aggfunc="mean")
print("\nMedia de ventas por mes:\n", ventas_por_mes)

ventas_cerradas_por_mes = df[df["ESTADO"] == "Cerrado"].pivot_table(
    values="VALOR_VENTA", index=df["FECHA"].dt.month, aggfunc="sum"
)
print("\nVentas cerradas por mes:\n", ventas_cerradas_por_mes)

ventas_por_trimestre = df.pivot_table(values="VALOR_VENTA", index=df["FECHA"].dt.to_period("Q"), aggfunc="count")
print("\nVentas por trimestre:\n", ventas_por_trimestre)

productos_multiples_ciudades = df.pivot_table(values="CIUDAD", index="PRODUCTO", aggfunc=lambda x: x.nunique())
productos_mas_3_ciudades = productos_multiples_ciudades[productos_multiples_ciudades["CIUDAD"] > 3]
print("\nProductos vendidos en más de 3 ciudades:\n", productos_mas_3_ciudades)

print("\nNúmero de registros duplicados:", df.duplicated().sum())
df_sin_duplicados = df.drop_duplicates()
print("Número de registros después de eliminar duplicados:", len(df_sin_duplicados))

df_limpio = df.dropna(subset=["CLIENTE", "PRODUCTO", "VALOR_VENTA"])
print("\nNúmero de registros después de eliminar nulos en columnas clave:", len(df_limpio))

df["UTILIDAD"] = df["VALOR_VENTA"] * 0.95
utilidad_por_producto = df.pivot_table(values="UTILIDAD", index="PRODUCTO", aggfunc="sum")
producto_mayor_utilidad = utilidad_por_producto["UTILIDAD"].idxmax()
print("\nProducto con mayor utilidad total:", producto_mayor_utilidad)
print("Utilidad total de ese producto:", utilidad_por_producto["UTILIDAD"].max())



#Groupby() con Pandas:

#Valor total de ventas por ciudad
ventas_por_ciudad_groupby = df.groupby("CIUDAD")["VALOR_VENTA"].sum()
print("\nValor total de ventas por ciudad:\n", ventas_por_ciudadn, "\n")


#promedio de comisión por vendedor
promedio_comision_por_vendedor = df.groupby("VENDEDOR")["COMISION"].mean()
print("\nPromedio de comisión por vendedor:\n", promedio_comision_por_vendedor, "\n")

#Numero de ventas por estado y ciudad
ventas_por_estado_ciudad = df.groupby(["ESTADO", "CIUDAD"]).size()
reset_index(name='NUMERO_VENTAS')
print("\nNúmero de ventas por estado y ciudad:\n", ventas_por_estado_ciudad, "\n")

#Categoria de productos más vendidos por ciudad
categoria_mas_vendida_por_ciudad = df.groupby("CIUDAD")["PRODUCTO"].agg(lambda x: x.value_counts().idxmax())
print("\nCategoría de productos más vendidos por ciudad:\n", categoria_mas_vendida_por_ciudad, "\n")

#Total de ventas por vendedor y ciudad
ventas_por_vendedor_ciudad = df.groupby(["VENDEDOR", "CIUDAD"])["VALOR_VENTA"].sum()
print("\nTotal de ventas por vendedor y ciudad:\n", ventas_por_vendedor_ciudad, "\n")

#Ventas cerrradas por vendedor y ciudad
ventas_cerradas_por_vendedor_ciudad = df[df["ESTADO"] == "Cerrado"].groupby(["VENDEDOR", "CIUDAD"])["VALOR_VENTA"].sum()
print("\nVentas cerradas por vendedor y ciudad:\n", ventas_cerradas_por_vendedor_ciudad, "\n")

