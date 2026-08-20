def auditar_evento(nivel, *etiquetas, **metadatos):
    partes = [f"[{nivel.upper()}]"]

    if etiquetas:
        tags = ", ".join(f"#{t}" for t in etiquetas)
        partes.append(f"Tags: {tags}")

    if metadatos:
        meta = ", ".join(f"{k}: {v}" for k, v in metadatos.items())
        partes.append(f"Metadatos -> {meta}")

    print(" | ".join(partes))


if __name__ == "__main__":
    auditar_evento("error", "seguridad", "auth", usuario="admin", ip="192.168.1.50", intento=3)
    auditar_evento("info")                          
    auditar_evento("warning", "rendimiento")         
    auditar_evento("debug", cpu="80%", memoria="60%")  
