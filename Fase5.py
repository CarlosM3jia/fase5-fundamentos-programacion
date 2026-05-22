# ==================================================
# Programa: Auditoría de Inventario y Reabastecimiento
# Curso: Fundamentos de Programación - UNAD
# Autor: Carlos Mario Mejia Flórez
# ==================================================

# Función para calcular la cantidad a solicitar
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Función para mostrar el informe
def generar_informe(inventario):

    print("\n========== INFORME DE REABASTECIMIENTO ============\n")

    print("{:<8} {:<15} {:<15} {:<15} {:<15}".format(
        "Código", "Artículo", "Stock Actual",
        "Stock Mínimo", "Pedido"))

    print("-" * 75)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        pedido = calcular_pedido(stock_actual, stock_minimo)

        print("{:<8} {:<15} {:<15} {:<15} {:<15}".format(
            codigo,
            nombre,
            stock_actual,
            stock_minimo,
            pedido
        ))

# Matriz del inventario
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Impresora", 5, 5],
    ["A005", "Memoria USB", 2, 12]
]

# Llamado principal
generar_informe(inventario)