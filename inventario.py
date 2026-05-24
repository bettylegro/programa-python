# funcion para auditar inventario 
def auditar_inventario(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:    return 0 

    
# matriz del inventario
# [codigo, nombre, stock_actual, stock_minimo]
inventario = [
    ["Bet01", "helados de mora", 15, 25],
    ["Bet02", "paletas de mango biche", 30, 50],
    ["Bet03", "helados de 5 litros",25, 40],
    ["Bet04", "helados de vainilla", 30, 20],
    ["Bet05", "helados de macadamia",28, 35],
]    
    
    
    
print("Lista de pedidos:")
print("-------------------")

# recorrer la matriz del inventario y auditar cada producto
for producto in inventario:
    codigo = producto[0]
    nombre = producto[1]
    stock_actual = producto[2]
    stock_minimo = producto[3]

    # llamar a la funcion 
    cantidad = auditar_inventario(stock_actual, stock_minimo)


    #mostrar el resultado de la auditoria
    if cantidad > 0:
        print(f"producto: {nombre} - cantidad a pedir: {cantidad}")
    else:     print(f"producto: {nombre} - cantidad a pedir: 0 ")

