n1 = float(input("Ingrese el primer número: "))
n2 = float(input("Ingrese el segundo número: "))
n3 = float(input("Ingrese el tercer número: "))

lista = [n1, n2, n3]
mayor = max(lista)
medio = sorted(lista)[1]
menor = min(lista)
print(f"Orden de mayor a menor: {mayor}, {medio}, {menor}")