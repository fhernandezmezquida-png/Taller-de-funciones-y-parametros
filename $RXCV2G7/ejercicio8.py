dia = int(input("Ingrese el día: "))
mes = int(input("Ingrese el mes: "))
año = int(input("Ingrese el año: "))
 
if dia < 30:
        dia += 1
else:
        dia = 1
if mes < 12:
            mes += 1
else:
            mes = 1
            año += 1
 
print(f"El día siguiente es: {dia}/{mes}/{año}")