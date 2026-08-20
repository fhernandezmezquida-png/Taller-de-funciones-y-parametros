cantidad = int(input("Ingrese la cantidad de llantas a comprar: "))
 
if cantidad < 5:
        precio_unitario = 30000
elif 5 <= cantidad <= 10:
        precio_unitario = 25000
else:
        precio_unitario = 20000
         
total = cantidad * precio_unitario
print(f"Precio por llanta: {precio_unitario}")
print(f"Total a pagar por {cantidad} llantas: {total}")