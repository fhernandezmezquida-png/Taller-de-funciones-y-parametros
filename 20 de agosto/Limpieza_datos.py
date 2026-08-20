def limpieza_datos():
    ventas_dia = ["Electronica", "Ropa", "Alimentos", "Electronica", "Ropa", "Alimentos", "Electronica", "Juguetes", "Hogar"]
    ventas_dia_limpias = list(set(ventas_dia))  # Eliminar duplicados
    print("Ventas del día (sin duplicados):", ventas_dia_limpias)
    
    Frecuencia_ventas = {}
    for producto in ventas_dia:
        if producto in Frecuencia_ventas:
            Frecuencia_ventas[producto] += 1
        else:
            Frecuencia_ventas[producto] = 1
    
    print("Frecuencia de ventas por producto:", Frecuencia_ventas)
    
    categoria_top = None
    max_ventas = 0
    for categoria, cantidad in Frecuencia_ventas.items():
        if cantidad > max_ventas:
            max_ventas = cantidad
            categoria_top = categoria
    print(f"La categoría con más ventas es: {categoria_top} con {max_ventas} ventas.")
    
limpieza_datos()