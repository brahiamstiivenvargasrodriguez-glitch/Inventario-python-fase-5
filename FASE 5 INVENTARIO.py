# ---------------------------------------------------------
# Nombre del estudiante: Brayan Stiven Vargas Rodriguez
# Grupo: 213022_688
# Programa: Ingenieria de sistemas (fundamentos de programacion) 
# Código Fuente: autoría propia
# ---------------------------------------------------------
# -------------------------------------------------
# PROGRAMA DE AUDITORÍA DE INVENTARIO
# -------------------------------------------------

# Función para calcular la cantidad exacta a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Matriz de inventario
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    ["A001", "Arroz", 8, 20],
    ["A002", "Aceite", 15, 10],
    ["A003", "Azúcar", 5, 12],
    ["A004", "Café", 25, 25],
    ["A005", "Leche", 6, 18]
]


# Título de salida
print("===================================")
print("      LISTA DE PEDIDOS")
print("===================================")


# Recorrer la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamar la función
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock Actual:", stock_actual)
    print("Stock Mínimo:", stock_minimo)
    print("Cantidad a Pedir:", cantidad_pedir)
    print("-----------------------------------")
input("Presione Enter para salir...")