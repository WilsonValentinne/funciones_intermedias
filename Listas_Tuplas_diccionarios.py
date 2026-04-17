#carga de datos

ventas_totales = [
    {"fecha": "2024-02-10", "producto": "celular", "cantidad": 2, "precio": 300000.00},
    {"fecha": "2024-02-10", "producto": "auriculares", "cantidad": 5, "precio": 15000.50},
    {"fecha": "2024-02-11", "producto": "teclado", "cantidad": 3, "precio": 45000.00},
    {"fecha": "2024-02-11", "producto": "monitor", "cantidad": 1, "precio": 250000.00},
    {"fecha": "2024-02-12", "producto": "mouse", "cantidad": 7, "precio": 12000.00},
    {"fecha": "2024-02-12", "producto": "parlante", "cantidad": 2, "precio": 80000.00},
    {"fecha": "2024-02-13", "producto": "notebook", "cantidad": 1, "precio": 600000.00},
    {"fecha": "2024-02-13", "producto": "tablet", "cantidad": 4, "precio": 180000.00},
    {"fecha": "2024-02-14", "producto": "smartwatch", "cantidad": 6, "precio": 90000.00},
    {"fecha": "2024-02-14", "producto": "cargador", "cantidad": 10, "precio": 8000.00}
]

#Cálculo de Ingresos Totales
ingresos_totales = 0
for venta in ventas_totales:
    ingresos_totales += venta["cantidad"] * venta["precio"]
    print (venta["producto"])
    
print(f"Ingresos totales:  ${ingresos_totales}")

#Análisis del Producto Más Vendido
ventas_por_producto = {}
for venta in ventas_totales:
    producto = venta ["producto"]
    cantidad = venta ["cantidad"]
    
    if producto not in ventas_totales:
        ventas_por_producto [producto] = 0
    ventas_por_producto [producto] += cantidad
print (ventas_por_producto)

mas_vendido = max (ventas_por_producto, key=ventas_por_producto.get)
print (mas_vendido)

#Promedio de Precio por Producto:

precios_por_producto = {}

for venta in ventas_totales:
    producto = venta["producto"]
    precio = float(venta["precio"])
    cantidad = int(venta["cantidad"])

    if producto not in precios_por_producto:
        precios_por_producto[producto] = (0, 0)

    suma_actual, cantidad_actual = precios_por_producto[producto]

    precios_por_producto[producto] = (
        suma_actual + precio * cantidad,
        cantidad_actual + cantidad
    )

# cálculo del promedio
for producto, (suma, cantidad) in precios_por_producto.items():
    promedio = suma / cantidad
    print(f"{producto}: ${promedio:.2f}")


#Ventas por Día
for i, (suma,cantidad) in precios_por_producto.items():
    promedio = suma / cantidad
    print(f"{i}: {promedio}")
    
    
#Representación de Datos:
resumen_ventas = {}

for venta in ventas_totales:
    producto = venta["producto"]  
    cantidad = int(venta["cantidad"])
    precio = float(venta["precio"])
    ingresos = cantidad * precio 

    if producto not in resumen_ventas: 
        resumen_ventas[producto] = { 
            "cantidad_total": 0, 
            "ingresos_totales": 0 
        }

    resumen_ventas[producto]["cantidad_total"] += cantidad 
    resumen_ventas[producto]["ingresos_totales"] += ingresos 


for producto, datos in resumen_ventas.items():
    datos["precio_promedio"] = datos["ingresos_totales"] / datos["cantidad_total"]


for producto, datos in resumen_ventas.items():
    print(f"{producto}: {datos}")