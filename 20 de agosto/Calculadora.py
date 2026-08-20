def calculadora_descuento():
    precio = float(input("Ingrese el precio del producto: "))
    descuento = float(input("Ingrese el porcentaje de descuento (sin el símbolo %): "))

    precio_final = precio - (precio * (descuento / 100))
    print(f"El precio final después del descuento es: {precio_final:.2f}")
    
    cliente = input("Ingrese el nombre del cliente: ")
    print(f"Cliente: {cliente}")
    
    nombre_producto = input("Ingrese el nombre del producto: ")
    print(f"Producto: {nombre_producto}")
    
    membresia_vip = input("¿El cliente tiene membresía VIP? (sí/no): ").strip().lower()
    if membresia_vip == "sí":
        precio_final_vip = precio_final * 0.15  # Aplicar un 15% adicional de descuento para miembros VIP
        print(f"El precio final con descuento VIP es: {precio_final_vip:.2f}")
    
    cantidad_productos = int(input("Ingrese la cantidad de productos comprados: "))
    if cantidad_productos > 5:
        precio_final = precio_final * 0.9  # Aplicar un 10% adicional de descuento
        print(f"El precio final con descuento por cantidad es: {precio_final:.2f}")
    
    Total = precio_final * cantidad_productos
    print(f"El total a pagar por {cantidad_productos} productos es: {Total:.2f}")

calculadora_descuento()