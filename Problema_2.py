productos = [ 
    ["pollo_frito", "Plato_Tradicional", 36000],
    ["ajiaco", "Plato_Tradicional", 30000],
    ["churrasco", "Plato_Tradicional", 45000], 
    ["limonada", "bebida", 6000],
    ["jugo_natural","bebida",6500] 
    ["torta_de_chocolate", "postre", 8000],
    ["galletas", "postre", 4000],
    ["chuleta valluna", "Plato_Tradicional", 20000], 
    ["mojarra_frita","plato_tradicional", 40000],
    ["bandeja paisa", "Plato_Tradicional", 19000],
    ] 
categoria_objetivo = "plato_Tradicional" 
umbral = 21000 
descuento = 0.15 
def calcular_precio_final(producto, categoria_objetivo, umbral):
    nombre = producto[0]
    categoria = producto[1] 
    precio_base = producto[2]
    if categoria == categoria_objetivo and precio_base > umbral: 
        valor_descuento = precio_base * descuento  
        precio_final = precio_base - valor_descuento  
    else:
        precio_final = precio_base 
    return precio_final  
print("===") 
print(" Promociones de restaurante") 
print("===") 
print("categoria promocional:, categoria_objetivo") 
print("umbral de precio: $", umbral)
print("descuento aplicado: 15%")
for producto in productos: 
    nombre = producto[0] 
    precio_base = producto[2] 
    precio_final = calcular_precio_final(producto, categoria_objetivo, umbral) 
    print("producto:", nombre)
    print("precio_base: $", precio_base) 
    print("precio_final: $", round (precio_final)) 
    print("===") 
    print("fin del programa")
