# Estudiante: Janner José Garnica Carrillo
# Grupo: 213022_394
# Programa: Fundamentos de programación
# Codigo Fuente: autoria propia
# Problema: 2

menu = [
    ["Limonada", "Bebidas", 7000],
    ["Cafe", "Bebidas", 4000],
    ["Hamburguesa", "Platos fuertes", 12000],
    ["Pizza", "Platos fuertes", 22000],
    ["Ensalada", "Entradas", 9000],
    ["Pastel de chocolate", "Postres", 8000],
]

categoria_objetivo = "Platos fuertes"
umbral_precio = 15000
descuento = 0.15


def calcular_precio_final(producto):
    _, categoria, precio_base = producto

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        return precio_base - (precio_base * descuento)

    return precio_base


print("\nProducto | Precio base | Precio final")

for producto in menu:
    nombre, _, precio_base = producto
    precio_final = calcular_precio_final(producto)
    print(f"{nombre} | ${precio_base:,.2f} | ${precio_final:,.2f}")