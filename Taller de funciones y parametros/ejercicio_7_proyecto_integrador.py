def limpiar_payload(payload):
    """Recorre recursivamente el payload y limpia (strip) todas las cadenas de texto."""
    if isinstance(payload, str):
        return payload.strip()
    if isinstance(payload, dict):
        return {k: limpiar_payload(v) for k, v in payload.items()}
    if isinstance(payload, list):
        return [limpiar_payload(v) for v in payload]
    return payload


class EventDispatcher:
    def __init__(self, detener_en_error=False):
        self._listeners = {}
        self.opciones = {"detener_en_error": detener_en_error}

    def registrar(self, nombre_evento, callback):
        """Guarda una función callback asociada a un nombre de evento."""
        self._listeners.setdefault(nombre_evento, []).append(callback)

    def emitir(self, nombre_evento, datos=None):
        """Limpia recursivamente el payload y lo desempaqueta al invocar cada listener."""
        datos = limpiar_payload(datos or {})

        for callback in self._listeners.get(nombre_evento, []):
            try:
                callback(**datos)  # unpacking dinámico del payload
            except Exception as e:
                print(f"  [ERROR en listener de '{nombre_evento}']: {e}")
                if self.opciones["detener_en_error"]:
                    raise


if __name__ == "__main__":
    dispatcher = EventDispatcher(detener_en_error=False)

    def on_login(usuario, ip):
        print(f"  [Listener 1] Login registrado -> usuario={usuario}, ip={ip}")

    def on_login_auditoria(usuario, ip):
        print(f"  [Listener 2] Auditoría de seguridad -> {usuario} desde {ip}")

    dispatcher.registrar("login", on_login)
    dispatcher.registrar("login", on_login_auditoria)

    # Payload con espacios "sucios" que serán limpiados recursivamente
    payload = {"usuario": "  fabian  ", "ip": " 192.168.1.10 "}
    dispatcher.emitir("login", payload)

    # Evento sin listeners registrados: no pasa nada, no revienta
    dispatcher.emitir("logout", {"usuario": "fabian"})
