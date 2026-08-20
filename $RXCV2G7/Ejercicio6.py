dia = int(input("Ingrese el día: "))
mes = int(input("Ingrese el mes: "))
año = int(input("Ingrese el año: "))
 
if 1 <= mes <= 12 and 1 <= dia <= 30 and año > 0:
        print("La fecha es correcta")
else:
        print("La fecha es incorrecta")