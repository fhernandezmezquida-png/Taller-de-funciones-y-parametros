compra = float(input("Ingrese el valor de la compra: "))
 
if compra > 300000:
    descuento = compra * 0.20
    total = compra - descuento
    print(f"Descuento aplicado: {descuento}")
    print(f"Total a pagar: {total}")
else:
    print(f"No aplica descuento. Total a pagar: {compra}")