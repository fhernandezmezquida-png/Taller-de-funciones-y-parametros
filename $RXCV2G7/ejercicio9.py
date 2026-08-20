nota = int(input("Ingrese una nota entera entre 0 y 10: "))
nombres = ["cero", "uno", "dos", "tres", "cuatro", "cinco",
               "seis", "siete", "ocho", "nueve", "diez"]
 
if 0 <= nota <= 10:
        print(f"La nota en letras es: {nombres[nota]}")
else:
        print("Nota fuera de rango (debe estar entre 0 y 10)")