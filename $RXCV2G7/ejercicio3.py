n1 = int(input("Ingrese el primer número: "))
n2 = int(input("Ingrese el segundo número: "))
if n1 == 0 or n2 == 0:
        print("No se puede determinar múltiplos con el número 0")
elif n1 % n2 == 0:
        print(f"{n1} es múltiplo de {n2}")
elif n2 % n1 == 0:
        print(f"{n2} es múltiplo de {n1}")
else:
        print("Ninguno es múltiplo del otro")