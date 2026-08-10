import pandas as pd
from google import genai

top_5_productos = pd.read_excel("reporte_ventas.xlsx", sheet_name="Top productos")

ingreso_por_region = pd.read_excel("reporte_ventas.xlsx", sheet_name="Por región")



tabla_top_5 = top_5_productos.to_string(index=False)

tabla_por_region = ingreso_por_region.to_string(index=False)



mensaje = f"""

Analiza estos resultados de ventas y dame un resumen ejecutivo breve

(máximo 3 puntos) con insights clave y una recomendación accionable.

Sé directo, en español, sin rodeos.

Top 5 producto/región por ingreso:

{tabla_top_5}

Ingreso total por región:

{tabla_por_region}

"""

cliente = genai.Client()

respuesta = cliente.models.generate_content(

model="gemini-flash-latest",

contents=mensaje,

)

resumen_generado = respuesta.text

print("📊 Resumen ejecutivo generado por IA:\n")
print(resumen_generado)
