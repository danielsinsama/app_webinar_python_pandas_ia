import pandas as pd

ventas = pd.read_csv("ventas.csv")

ventas = ventas.dropna()

ventas = ventas.drop_duplicates()

ventas["ingreso"] = ventas["cantidad"] * ventas["precio"]

ingreso_por_producto_y_region = (

ventas.groupby(["producto", "region"])["ingreso"]

.sum()

.round(2)

.sort_values(ascending=False)

)


top_5_productos = ingreso_por_producto_y_region.head(5)


ingreso_por_region = (

ventas.groupby("region")["ingreso"]

.sum()

.round(2)

.sort_values(ascending=False)

)

print("Top 5 productos")
print("---------------")
print(top_5_productos)

print("Ingreso por región")
print('----------')
print(ingreso_por_region)

with pd.ExcelWriter("reporte_ventas.xlsx") as excel:

    top_5_productos.reset_index().to_excel(excel, sheet_name="Top productos", index=False)
    ingreso_por_region.reset_index().to_excel(excel, sheet_name="Por región", index=False)