dia = int(input("Ingrese el día: "))
mes = int(input("Ingrese el mes: "))
anio = int(input("Ingrese el año: "))
 
fecha_valida = False
 
if anio > 0 and 1 <= mes <= 12:
    if mes in (1, 3, 5, 7, 8, 10, 12):
        if 1 <= dia <= 31:
                fecha_valida = True
        elif mes in (4, 6, 9, 11):
            if 1 <= dia <= 30:
                fecha_valida = True
        elif mes == 2:
            if 1 <= dia <= 28:
                fecha_valida = True
 
    if fecha_valida:
        print("La fecha es correcta")
    else:
        print("La fecha es incorrecta")