menu = [
    ["Hamburguesa Doble", "Platos Fuertes", 25.00],
    ["Pizza Pepperoni", "Platos Fuertes", 18.00],
    ["Ensalada César", "Entradas", 12.00],
    ["Sopa de Tortilla", "Entradas", 8.00],
    ["Pastel de Chocolate", "Postres", 15.00],
    ["Helado de Vainilla", "Postres", 6.00]
]

def calcular_precio_final(producto, categoria_objetivo, umbral):
    categoria = producto[1]
    precio_base = producto[2]
    
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * 0.85
    else:
        precio_final = precio_base
        
    return precio_final

categoria_promocion = "Platos Fuertes"
umbral_precio = 20.00

print(f"{'Producto':<22} | {'Precio Base':<12} | {'Precio Final'}")
print("-" * 55)

for item in menu:
    precio_final = calcular_precio_final(item, categoria_promocion, umbral_precio)
    print(f"{item[0]:<22} | ${item[2]:<11.2f} | ${precio_final:.2f}")