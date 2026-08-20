numero = int(input("Ingrese un número de tres cifras: "))
 
if 100 <= numero <= 999:
        centena = numero // 100
        unidad = numero % 10
if centena == unidad:
    print(f"{numero} es capicúa")
else:
    print(f"{numero} no es capicúa")
