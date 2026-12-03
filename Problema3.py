# Problema 3 - Inventario
# Jhon Manuel Lemus Machado

inventario = [
    ["A001", "Arroz", 10, 25],
    ["A002", "Aceite", 30, 20],
    ["A003", "Leche", 5, 15],
    ["A004", "Azucar", 20, 20],
    ["A005", "Harina", 0, 12],
]

def calcular_cantidad_pedir(actual, minimo):
    if actual < minimo:
        return minimo - actual
    else:
        return 0

print("=== INVENTARIO ===")
for articulo in inventario:
    codigo, nombre, actual, minimo = articulo
    pedir = calcular_cantidad_pedir(actual, minimo)
    print(f"Articulo: {nombre} - Cantidad a pedir: {pedir}")
