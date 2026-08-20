def aplicar_impuesto(tasa_iva, lista_precios):
    print(f"  [Dentro-Antes]   tasa_iva={tasa_iva}  lista_precios={lista_precios}")

    
    for i in range(len(lista_precios)):
        lista_precios[i] = round(lista_precios[i] * (1 + tasa_iva), 2)

    
    tasa_iva = tasa_iva + 100  

    print(f"  [Dentro-Después] tasa_iva={tasa_iva}  lista_precios={lista_precios}")


if __name__ == "__main__":
    iva = 0.19
    precios = [1000, 2000, 3000]

    print(f"Antes de llamar   -> iva={iva}, precios={precios}")
    aplicar_impuesto(iva, precios)
    print(f"Después de llamar -> iva={iva}  (SIN CAMBIOS, es inmutable)")
    print(f"                     precios={precios}  (SÍ CAMBIÓ, es mutable)")
