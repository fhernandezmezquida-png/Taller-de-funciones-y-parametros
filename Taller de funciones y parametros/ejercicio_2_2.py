def agregar_bitacora_bug(mensaje, historial=[]):
    historial.append(mensaje)
    return historial



def agregar_bitacora(mensaje, historial=None):
    if historial is None:
        historial = []        
    historial.append(mensaje)
    return historial


if __name__ == "__main__":
    print("Versión CON BUG (el historial se arrastra entre llamadas):")
    print(" ", agregar_bitacora_bug("evento 1"))
    print(" ", agregar_bitacora_bug("evento 2"))  
    print(" ", agregar_bitacora_bug("evento 3")) 

    print("\nVersión CORREGIDA (cada llamada parte de cero):")
    print(" ", agregar_bitacora("evento 1"))
    print(" ", agregar_bitacora("evento 2"))
    print(" ", agregar_bitacora("evento 3"))
